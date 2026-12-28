#!/usr/bin/env node
// Kontrola štítků výsledku usnesení (Schváleno, Zrušeno, …). Spouští ji scripts/build.py.
// Štítek počítá jClassifyOutcome() v assets/helpers.js z textu usnesení. Bez dalšího projde jen
// jednoznačný případ: sloveso stojí hned za názvem orgánu a text neobsahuje jiné rozhodující sloveso.
// Ostatní musí být ručně ověřené proti textu v jednani/stitky-overene.json.
//
//   node scripts/kontrola-stitku.js            kontrola (chyba = nenulový návratový kód)
//   node scripts/kontrola-stitku.js --navrh    vypíše neověřené případy jako JSON k ručnímu posouzení
'use strict';
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const ROOT = path.join(__dirname, '..');
const OVERENE = path.join(ROOT, 'jednani/stitky-overene.json');

const src = fs.readFileSync(path.join(ROOT, 'assets/helpers.js'), 'utf8');
const od = src.indexOf('function jWordRe'), po = src.indexOf('// "Rada města revokuje');
if (od < 0 || po < 0) { console.error('kontrola štítků: v assets/helpers.js chybí klasifikace výsledků'); process.exit(1); }
const {klasifikuj, VZORY} = new Function(src.slice(od, po) + ';return {klasifikuj: jClassifyOutcome, VZORY: J_OUTCOME_PATTERNS}')();

const ORGAN = /^\s*(?:(?:Rada|Zastupitelstvo)(?:\s+města)?(?:\s+Pečky)?|FV|KV|(?:Finanční|Kontrolní) výbor|Školská rada|(?:\p{Lu}\p{Ll}+ )?[Kk]omise)\s+/u;
const ROZHODUJICI = ['Schváleno', 'Neschváleno', 'Zrušeno', 'Zamítnuto', 'Odvoláno', 'Nedoporučeno', 'Nesouhlasí', 'Vydáno'];
const cisty = t => (t || '').replace(/\s+/g, ' ').trim();
const otisk = t => crypto.createHash('sha1').update(cisty(t)).digest('hex').slice(0, 16);

function jednoznacne(t, stitek) {
  const organ = ORGAN.exec(t);
  if (!organ) return false;
  const zacatek = t.slice(organ[0].length);
  if (!VZORY.some(([re, label]) => { const m = re.exec(zacatek); return label === stitek && m && m.index === 0; })) return false;
  return !VZORY.some(([re, label]) => label !== stitek && ROZHODUJICI.includes(label) && re.test(t));
}

const overene = fs.existsSync(OVERENE) ? JSON.parse(fs.readFileSync(OVERENE, 'utf8')).usneseni : {};
const chyby = [], navrh = {};
let pocet = 0, rucne = 0;

function zkontroluj(jednani, typ, r) {
  const t = cisty(r.text), kde = `${jednani} ${r.n || ''}`.trim();
  const stitek = (klasifikuj(r.text) || {}).label || null;
  pocet++;
  // přijaté usnesení musí mít většinu (zastupitelstvo 11 z 21, rada 3 z 5)
  const minimum = {Zastupitelstvo: 11, Rada: 3}[typ];
  if (minimum && r.pro != null && r.pro < minimum) chyby.push(`${kde}: vedeno jako přijaté, ale pro je jen ${r.pro}`);
  const o = overene[otisk(t)];
  if (o) {
    rucne++;
    if (o.stitek !== stitek) chyby.push(`${kde}: štítek „${stitek}“, ověřeno „${o.stitek}“`);
  } else if (stitek && !jednoznacne(t, stitek)) {
    navrh[otisk(t)] = {usneseni: kde, stitek, text: t.slice(0, 400)};
    chyby.push(`${kde}: štítek „${stitek}“ není jednoznačný a není ověřený — „${t.slice(0, 120)}…“`);
  }
}

for (const d of fs.readdirSync(path.join(ROOT, 'jednani'))) {
  const f = path.join(ROOT, 'jednani', d, 'data.json');
  if (!fs.existsSync(f)) continue;
  const m = JSON.parse(fs.readFileSync(f, 'utf8')).meeting || {};
  (m.resolutions || []).forEach(r => zkontroluj(d, m.type, r));
  (m.agenda || []).forEach(a => {
    if (m.type === 'Zastupitelstvo' && a.rejected_vote && a.rejected_vote.pro >= 11)
      chyby.push(`${d} bod ${a.n}: vedeno jako nepřijaté, ale pro je ${a.rejected_vote.pro}`);
  });
}

if (process.argv.includes('--navrh')) { console.log(JSON.stringify(navrh, null, 1)); process.exit(0); }
if (chyby.length) {
  console.error(`Štítky usnesení: ${chyby.length} chyb. Postup: jednani/README.md → „Štítky výsledku usnesení“.`);
  chyby.forEach(c => console.error('  - ' + c));
  process.exit(1);
}
console.log(`OK  štítky usnesení (${pocet}, z toho ${rucne} ručně ověřených)`);
