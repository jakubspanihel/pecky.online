#!/usr/bin/env python3
"""Commit jen vlastních změn v repu, kde souběžně pracují jiné relace.

  save   --file F           uloží výchozí stav (HEAD + obsah rozpracovaných souborů)
  report --file F           roztřídí soubory podle toho, co se s nimi od `save` stalo
  stage  --file F PATH...   připraví do indexu jen změny provedené od `save`;
                            pracovní strom nechává beze změny
  replace --path P --pairs DIR
                            záložní cesta, když `stage` hlásí konflikt: vezme
                            verzi P z HEAD, provede na ní přesné náhrady
                            DIR/NN.old -> DIR/NN.new (každý old musí v HEAD
                            verzi být právě jednou) a výsledek dá do indexu

Obsah rozpracovaných souborů se při `save` ukládá přes `git hash-object -w`
do objektové databáze gitu, takže ho `stage` umí později dohledat.
Soubor F patří do scratchpadu relace (každá relace vlastní, ne sdílený).
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path


def run(args, input=None, check=True):
    r = subprocess.run(args, input=input, capture_output=True)
    if check and r.returncode != 0:
        sys.exit(f'CHYBA: {" ".join(args)}\n{r.stderr.decode("utf-8", "replace")}')
    return r


def git_root():
    return run(['git', 'rev-parse', '--show-toplevel']).stdout.decode().strip()


def head():
    return run(['git', 'rev-parse', 'HEAD']).stdout.decode().strip()


def dirty_files():
    """{cesta: 'XY'} pro změněné, přidané, smazané i nesledované soubory."""
    out = run(['git', 'status', '--porcelain=v1', '-z', '--untracked-files=all']).stdout
    entries = out.decode('utf-8').split('\0')
    files, i = {}, 0
    while i < len(entries):
        e = entries[i]
        i += 1
        if not e:
            continue
        xy, path = e[:2], e[3:]
        if xy[0] in 'RC':  # u přejmenování následuje ještě původní cesta
            i += 1
        files[path] = xy
    return files


def store_blobs(paths):
    """{cesta: blob-hash nebo 'DELETED'}; obsah uloží do objektové DB."""
    res = {p: 'DELETED' for p in paths if not os.path.lexists(p)}
    exist = [p for p in paths if os.path.isfile(p)]
    if exist:
        out = run(['git', 'hash-object', '-w', '--stdin-paths'],
                  input=('\n'.join(exist) + '\n').encode('utf-8')).stdout.decode().split()
        res.update(zip(exist, out))
    return res


def cmd_save(a):
    files = dirty_files()
    blobs = store_blobs(list(files))
    data = {'head': head(), 'files': {p: {'xy': files[p], 'blob': blobs.get(p)} for p in files}}
    Path(a.file).write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'Uloženo: HEAD {data["head"][:7]}, {len(files)} rozpracovaných souborů -> {a.file}')
    for p, v in sorted(data['files'].items()):
        print(f'  {v["xy"]} {p}')


def classify(base):
    now = dirty_files()
    cur = store_blobs(list(now))
    bf = base['files']
    out = {'nove': [], 'smisene': [], 'cizi': [], 'vycistene': []}
    for p in sorted(set(now) | set(bf)):
        if p not in bf:
            out['nove'].append(p)            # čistý při save, teď změněný
        elif p not in now:
            out['vycistene'].append(p)       # mezitím commitnutý nebo vrácený
        elif cur.get(p) != bf[p]['blob']:
            out['smisene'].append(p)         # cizí změny už při save + nové změny
        else:
            out['cizi'].append(p)            # beze změny od save -> cizí rozpracované
    return out


def cmd_report(a):
    base = json.loads(Path(a.file).read_text(encoding='utf-8'))
    moved = run(['git', 'log', '--oneline', f'{base["head"]}..HEAD']).stdout.decode().strip()
    if moved:
        print('POZOR: HEAD se od uložení posunul (commit jiné relace?):')
        print('  ' + moved.replace('\n', '\n  '))
    c = classify(base)
    popis = {
        'nove': 'NOVÉ — při save čisté, teď změněné (typicky vlastní; ověř, že je měnil tento běh)',
        'smisene': 'SMÍŠENÉ — cizí rozpracované už při save + od té doby další změny (stage přes merge)',
        'cizi': 'CIZÍ — rozpracované už při save a od té doby beze změny (necommitovat)',
        'vycistene': 'VYČIŠTĚNÉ — při save rozpracované, teď čisté (někdo je commitnul/vrátil)',
    }
    for k in ('nove', 'smisene', 'cizi', 'vycistene'):
        print(f'\n{popis[k]}: {len(c[k])}')
        for p in c[k]:
            print(f'  {p}')


def blob_of_head(path):
    r = run(['git', 'rev-parse', '-q', '--verify', f'HEAD:{path}'], check=False)
    return r.stdout.decode().strip() if r.returncode == 0 else None


def cat(blob, dest):
    Path(dest).write_bytes(run(['git', 'cat-file', 'blob', blob]).stdout if blob else b'')


def mode_of(path):
    out = run(['git', 'ls-files', '-s', '--', path]).stdout.decode().split()
    if out:
        return out[0]
    return '100755' if os.access(path, os.X_OK) else '100644'


def cmd_stage(a):
    base = json.loads(Path(a.file).read_text(encoding='utf-8'))
    bf = base['files']
    konflikty = []
    for p in a.paths:
        if p not in bf:
            run(['git', 'add', '--', p])
            print(f'  add      {p}')
            continue
        bblob = bf[p]['blob']
        if not os.path.isfile(p) or bblob == 'DELETED':
            print(f'  PŘESKOČENO {p}: smazání/obnovení souboru s cizí změnou řeš ručně')
            konflikty.append(p)
            continue
        with tempfile.TemporaryDirectory() as td:
            ours, basef, theirs = (os.path.join(td, n) for n in ('head', 'base', 'work'))
            cat(blob_of_head(p), ours)   # HEAD verze (bez cizích změn)
            cat(bblob, basef)            # stav při save (HEAD + cizí změny)
            Path(theirs).write_bytes(Path(p).read_bytes())  # teď (+ vlastní změny)
            r = run(['git', 'merge-file', '-p', ours, basef, theirs], check=False)
            if r.returncode != 0:
                print(f'  KONFLIKT {p}: vlastní změny sousedí s cizími ({r.returncode}), '
                      'stage ručně (viz SKILL.md, „Ruční náhrada nad HEAD")')
                konflikty.append(p)
                continue
            target = os.path.join(td, 'target')
            Path(target).write_bytes(r.stdout)
            blob = run(['git', 'hash-object', '-w', target]).stdout.decode().strip()
        run(['git', 'update-index', '--add', '--cacheinfo', f'{mode_of(p)},{blob},{p}'])
        print(f'  merge    {p}  (HEAD + vlastní změny, cizí zůstávají jen v pracovním stromu)')
    print('\nZkontroluj: git diff --cached --stat  a  git diff --cached -- <soubor>')
    if konflikty:
        sys.exit(1)


def cmd_replace(a):
    import difflib
    pairs_dir = Path(a.pairs)
    olds = sorted(pairs_dir.glob('*.old'))
    if not olds:
        sys.exit(f'CHYBA: v {pairs_dir} nejsou žádné soubory *.old')
    hb = blob_of_head(a.path)
    if not hb:
        sys.exit(f'CHYBA: {a.path} v HEAD neexistuje — nový soubor stačí `git add`')
    base = run(['git', 'cat-file', 'blob', hb]).stdout.decode('utf-8')
    text = base
    for o in olds:
        n = o.with_suffix('.new')
        if not n.exists():
            sys.exit(f'CHYBA: k {o.name} chybí {n.name}')
        old, new = o.read_text(encoding='utf-8'), n.read_text(encoding='utf-8')
        cnt = text.count(old)
        if cnt != 1:
            sys.exit(f'CHYBA: {o.name} je v HEAD verzi {cnt}× (musí být právě 1×) — '
                     'kotva se asi překrývá s cizí změnou, zvol užší/jinou')
        text = text.replace(old, new, 1)
    with tempfile.NamedTemporaryFile('w', encoding='utf-8', delete=False) as t:
        t.write(text)
    blob = run(['git', 'hash-object', '-w', t.name]).stdout.decode().strip()
    os.unlink(t.name)
    run(['git', 'update-index', '--cacheinfo', f'{mode_of(a.path)},{blob},{a.path}'])
    print(f'  replace  {a.path}: {len(olds)} náhrad nad HEAD, dáno do indexu')
    print('  místa změn proti HEAD (řádky):')
    sm = difflib.SequenceMatcher(None, base.split('\n'), text.split('\n'), autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != 'equal':
            print(f'    {tag:7} HEAD {i1 + 1}–{i2}  ->  nové {j1 + 1}–{j2}')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    for name in ('save', 'report', 'stage'):
        s = sub.add_parser(name)
        s.add_argument('--file', required=True, help='soubor se snímkem (ve scratchpadu relace)')
        if name == 'stage':
            s.add_argument('paths', nargs='+', help='cesty relativně ke kořeni repa')
    s = sub.add_parser('replace')
    s.add_argument('--path', required=True, help='soubor relativně ke kořeni repa')
    s.add_argument('--pairs', required=True, help='adresář s dvojicemi NN.old / NN.new')
    a = ap.parse_args()
    if hasattr(a, 'file'):
        a.file = os.path.abspath(a.file)
    if a.cmd == 'replace':
        a.pairs = os.path.abspath(a.pairs)
    os.chdir(git_root())
    {'save': cmd_save, 'report': cmd_report, 'stage': cmd_stage, 'replace': cmd_replace}[a.cmd](a)


if __name__ == '__main__':
    main()
