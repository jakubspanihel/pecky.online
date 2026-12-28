// Porovná usnesení rady a zastupitelstva s mesto-pecky.usneseni.cz. Běží ve stránce
// usneseni.cz v Claude in Chrome (přímé stahování skriptem server odmítá). Postup:
// jednani/README.md → „Porovnání usnesení s usneseni.cz“.
//
//   1. python3 jednani/scripts/porovnat-usneseni.py priprav --vystup <soubor>.json
//   2. otevřít libovolnou stránku usneseni.cz, vložit tento soubor do javascript_tool
//   3. <soubor>.json nahrát do políčka „porovnani-vstup“ (file_upload)
//   4. UZ.spust()  → běží na pozadí; UZ.stav() ukazuje průběh, UZ.rozdily rozdíly
window.UZ = (() => {
  const PAUZA = 6000, PO_ODMITNUTI = 180000;   // server po sérii rychlých dotazů vrací 429
  let vstup = document.getElementById('porovnani-vstup');
  if (!vstup) {
    vstup = document.createElement('input');
    vstup.type = 'file'; vstup.id = 'porovnani-vstup'; vstup.setAttribute('aria-label', 'porovnani-vstup');
    document.body.prepend(vstup);
  }
  // worker stránka usneseni.cz nedovolí; karta proto musí zůstat vidět, jinak Chrome časovače zpomalí
  const spi = ms => new Promise(r => setTimeout(r, ms));

  const bezMezer = s => (s || '').replace(/[\s\u200b\ufeff]+/g, '');
  const cisty = s => (s || '').replace(/\s+/g, ' ').trim();
  const jmena = s => s.split(/,(?!\s*(?:Ph\.?D|LL\.?M|MBA|MSc|DiS|CSc)\b)/).map(cisty).filter(Boolean);

  function radek(tr) {
    const td = tr.children;
    const a = td[0].querySelector('a');
    const telo = td[1].cloneNode(true);
    const b = [...telo.querySelectorAll('b')];
    const bod = b.find(x => /Bod programu/.test(x.textContent));
    const text = b.find(x => /Text přijatého usnesení/.test(x.textContent));
    let item = '';
    for (let n = bod && bod.nextSibling; n && n.nodeName !== 'BR'; n = n.nextSibling) item += n.textContent;
    let html = '';
    for (let n = text && text.nextSibling; n; n = n.nextSibling) html += n.outerHTML || n.textContent;
    // zalomení řádků zdroje (<br>, odstavce) zachovat, ať jde text z rozdílu rovnou převzít
    const box = tr.ownerDocument.createElement('div');
    box.innerHTML = html.replace(/\s*\n\s*/g, ' ').replace(/<br[^>]*>|<\/p>|<\/li>|<\/div>|<\/tr>/g, '$&\n');
    const obsah = box.textContent.replace(/[ \t\u00a0]+/g, ' ').replace(/ ?\n\s*/g, '\n');
    const hl = cisty(td[td.length - 1].textContent);
    const h = k => { const m = new RegExp(k + ':\\s*\\((\\d+)\\)(.*?)(?=(?:pro|proti|zdržel se|nehlasoval\\w*):|$)').exec(hl);
                     return m ? {n: +m[1], kdo: jmena(m[2])} : null; };
    return {n: cisty(a ? a.textContent : td[0].textContent), url: a ? a.getAttribute('href') : null, item: cisty(item),
            text: obsah.replace(/\u200b/g, '').trim(), pro: h('pro'), proti: h('proti'), zdrzel: h('zdržel se')};
  }

  function porovnej(j, web) {
    const out = [], podle = new Map(web.map(r => [r.n, r]));
    j.usneseni.forEach(u => {
      const w = podle.get(u.n);
      if (!w) return out.push({id: j.id, n: u.n, co: 'na webu navíc'});
      podle.delete(u.n);
      if (bezMezer(u.text) !== bezMezer(w.text)) out.push({id: j.id, n: u.n, co: 'text', my: u.text, zdroj: w.text});
      if (bezMezer(u.item) !== bezMezer(w.item)) out.push({id: j.id, n: u.n, co: 'bod', my: u.item, zdroj: w.item});
      ['pro', 'proti', 'zdrzel'].forEach(k => {
        if (!w[k]) return;
        if (u[k] !== w[k].n) out.push({id: j.id, n: u.n, co: k, my: u[k], zdroj: w[k].n});
        const my = (u.jmena && u.jmena[k]) || null;
        if (my && w[k].kdo.length && [...my].map(cisty).sort().join('|') !== [...w[k].kdo].sort().join('|'))
          out.push({id: j.id, n: u.n, co: 'jména ' + k, my: my.join(', '), zdroj: w[k].kdo.join(', ')});
      });
    });
    podle.forEach(w => out.push({id: j.id, n: w.n, co: 'na webu chybí', zdroj: w.text}));
    return out;
  }

  const UZ = {fronta: [], hotovo: {}, rozdily: [], chyby: [], odmitnuti: 0, bezi: false};
  vstup.addEventListener('change', async () => { UZ.fronta = JSON.parse(await vstup.files[0].text()); });
  UZ.spust = async () => {
    if (UZ.bezi) return 'už běží';
    UZ.bezi = true; UZ.chyby = [];
    for (const j of UZ.fronta) {
      if (UZ.hotovo[j.id]) continue;
      for (let pokus = 0; pokus < 4; pokus++) {
        try {
          const u = new URL(j.url);
          const resp = await fetch(u.pathname + u.search, {signal: AbortSignal.timeout(30000)});
          if (resp.status === 429) { UZ.odmitnuti++; await spi(PO_ODMITNUTI); continue; }
          if (!resp.ok) throw new Error('HTTP ' + resp.status);
          const d = new DOMParser().parseFromString(await resp.text(), 'text/html');
          const tab = [...d.querySelectorAll('table')].find(t => /Číslo usnesení/.test(t.textContent));
          if (!tab) throw new Error('stránka bez tabulky usnesení');
          const web = [...tab.rows].filter(tr => tr.cells.length > 2 && tr.cells[0].tagName === 'TD').map(radek);
          const r = porovnej(j, web);
          UZ.rozdily.push(...r);
          UZ.hotovo[j.id] = {web: web.length, my: j.usneseni.length, rozdily: r.length};
          break;
        } catch (e) { if (pokus === 3) UZ.chyby.push(j.id + ': ' + e.message); else await spi(20000); }
      }
      await spi(PAUZA);
    }
    UZ.bezi = false;
  };
  UZ.stav = () => ({fronta: UZ.fronta.length, hotovo: Object.keys(UZ.hotovo).length, rozdily: UZ.rozdily.length,
    chyby: UZ.chyby, odmitnuti: UZ.odmitnuti, bezi: UZ.bezi,
    porovnano: Object.values(UZ.hotovo).reduce((s, x) => s + x.my, 0)});
  return UZ;
})();
'připraveno'
