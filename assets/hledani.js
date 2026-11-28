// ===== assets/hledani.js — fulltext se skloňováním, sdílený všemi vyhledávacími poli na webu =====
// Načítá se v <head> každé stránky (templates/page.html), aby byl k dispozici i skriptům sekcí.
//
// Z hledaného slova se odtrhne jedna běžná koncovka (zbýt musí aspoň 4 znaky), takže „dotace“ najde
// i „dotaci“. Hledá se bez ohledu na diakritiku a velikost písmen; všechna slova musí být v textu.
// Vzor je vždy začátkem hledaného slova, takže najde všechno, co by našla i přesná shoda.
// Nejde o plnou českou gramatiku (např. „dům“ nenajde „domu“).
//
//   const h = hHledac(dotaz, min);  // min = nejkratší délka slova, které se hledá (výchozí 1)
//   h.slova                          // hledaná slova tak, jak byla zadána
//   h.test(hNorm(text))              // jsou v textu všechna slova?
//   hZvyrazni(html, h.slova)         // <mark> kolem nalezených slov v už escapovaném HTML

function hNorm(s){
  return (s || '').toString().normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
}

const H_KONCOVKY = ['ami','emi','imi','ymi','ich','ych','ech','ach','ove','ovi','eho','emu','ou','um','em','im','ym','am','mi','ho','mu','a','e','i','o','u','y'];

// slovo -> vzor (zdroj regexu) nad textem upraveným hNorm()
function hVzor(slovo){
  const w = hNorm(slovo);
  // slova s číslicemi nebo jinými znaky než písmeny se hledají beze změny
  if (!/^[a-z]+$/.test(w)) return w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const k = H_KONCOVKY.find(k => w.endsWith(k) && w.length - k.length >= 4);
  let kmen = k ? w.slice(0, -k.length) : w;
  // pohyblivé e: pozemek / pozemku. Zadaný tvar se hledá vždy; tvar bez e jen před pádovou koncovkou,
  // aby „Marek“ nenašel „marketing“
  if (kmen.length >= 5 && /[^aeiouy]e[kc]$/.test(kmen)) {
    const bezE = kmen.slice(0, -2) + kmen.slice(-1);
    kmen = '(?:' + kmen + '|' + bezE + '(?=[aiouy]|em?\\b|ech\\b|\\b))';
  } else if (kmen.length >= 4 && /[^aeiouy][kc]$/.test(kmen)) {
    kmen = '(?:' + kmen + '|' + kmen.slice(0, -1) + 'e' + kmen.slice(-1) + ')';
  }
  return kmen.replace(/^(.*?)sml(?:ouv|uv)/, '$1sml(?:ouv|uv)');   // smlouva / smluv
}

function hSlova(dotaz, min){
  return (dotaz || '').trim().split(/\s+/).filter(w => w.length >= (min || 1));
}

function hHledac(dotaz, min){
  const slova = hSlova(dotaz, min);
  const vzory = slova.map(w => new RegExp(hVzor(w)));
  return {
    slova: slova,
    vzory: vzory,
    test: norm => vzory.every(v => v.test(norm))
  };
}

// stejný vzor pro zvýraznění v původním textu: s diakritikou a až do konce slova
const H_DIAKR = {a:'[aá]', c:'[cč]', d:'[dď]', e:'[eéě]', i:'[ií]', n:'[nň]', o:'[oó]', r:'[rř]', s:'[sš]', t:'[tť]', u:'[uúů]', y:'[yý]', z:'[zž]'};
function hZvyrazni(html, slova){
  slova.forEach(w => {
    const vzor = hVzor(w).replace(/\\.|[a-z]/g, c => H_DIAKR[c] || c);
    if (!vzor) return;
    // (?![^<]*>) = nezasahovat dovnitř HTML značek
    try { html = html.replace(new RegExp('(' + vzor + '\\p{L}*)(?![^<]*>)', 'giu'), '<mark>$1</mark>'); }
    catch (e) {
      // vzor se speciálními znaky režim „u“ odmítne — zvýrazní se přesný text
      try { html = html.replace(new RegExp('(' + vzor + ')(?![^<]*>)', 'gi'), '<mark>$1</mark>'); } catch (e2) {}
    }
  });
  return html;
}

// ----- hledaný text v URL (#…), aby šlo hledání poslat odkazem -----
// Stránky bez jiného použití hashe: #dotace (viz hPoleVHashi). Stránky, kde hash drží i něco dalšího
// (záložku, typ jednání, měsíc): segment hledat=dotace, např. #rada&hledat=dotace.
// Mezery se zapisují jako +. Zapisuje se přes replaceState, ať psaní nezaplní historii prohlížeče.
function hHashKod(text){
  return encodeURIComponent((text || '').trim()).replace(/%20/g, '+');
}
function hHashDekod(x){
  x = (x || '').replace(/\+/g, ' ');
  try { return decodeURIComponent(x); } catch (e) { return x; }
}
// přepíše hash (bez úvodního #); prázdný ho odstraní
function hHashNastav(hash, search){
  if (search === undefined) search = location.search;
  try { history.replaceState(null, '', location.pathname + search + (hash ? '#' + hash : '')); } catch (e) { /* bez úpravy URL */ }
}
// -> {hledat: text | null, zbytek: ostatní segmenty hashe}
function hHashCti(hash){
  const casti = (hash === undefined ? location.hash : hash).replace(/^#/, '').split('&').filter(Boolean);
  const h = casti.find(c => c.startsWith('hledat='));
  return {hledat: h === undefined ? null : hHashDekod(h.slice(7)), zbytek: casti.filter(c => c !== h).join('&')};
}
function hHashZapis(zbytek, text){
  const kod = hHashKod(text);
  hHashNastav([zbytek, kod && 'hledat=' + kod].filter(Boolean).join('&'));
}
// pole na stránce, kde hash neslouží k ničemu jinému: celý hash = hledaný text.
// Volat před prvním vykreslením (hodnotu z URL jen vloží do pole); spustit() = přehledání po změně hashe.
function hPoleVHashi(input, spustit){
  let timer = null;
  const zHashe = () => { input.value = hHashDekod(location.hash.slice(1)); };
  if (location.hash) zHashe();
  input.addEventListener('input', () => { clearTimeout(timer); timer = setTimeout(() => hHashNastav(hHashKod(input.value)), 150); });
  window.addEventListener('hashchange', () => { zHashe(); spustit(); });
}
