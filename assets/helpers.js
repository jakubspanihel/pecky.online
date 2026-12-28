// ===== assets/helpers.js — čisté pomocné funkce sdílené napříč sekcemi =====
// Vzniklo migrací z jednosouborového index.html: tyhle funkce byly původně
// definované jen jednou (protože celý web běžel na jedné stránce) a používaly
// je zároveň sekce Jednání, Pečecké noviny i Lidé. Načíst PŘED
// content/jednani.html, content/noviny.html a content/lide.html.

function jStripDiacritics(s){
  return (s || '').toString().normalize('NFD').replace(/[̀-ͯ]/g, '');
}
function jNorm(s){ return jStripDiacritics(s).toLowerCase(); }

function jEscapeHtml(s){
  return (s || '').replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
}

function jHighlight(text, rawQuery){
  return hZvyrazni(jEscapeHtml(text || ''), hSlova(rawQuery, 2));   // assets/hledani.js
}

const J_TITLE_RE = /^(Ing\.|Mgr\.|Bc\.|MUDr\.|PhDr\.|JUDr\.|RNDr\.|MgA\.|PaedDr\.|Ph\.D\.|CSc\.|DiS\.|MSc\.|M\.Sc\.|MBA|MPA|arch\.|doc\.|prof\.|LL\.M\.|ml\.|st\.)$/i;
function jInitials(name){
  const parts = (name || '').split(/[\s,]+/).filter(p => p && !J_TITLE_RE.test(p));
  if (!parts.length) return '?';
  const first = parts[0][0] || '';
  const last = parts.length > 1 ? parts[parts.length - 1][0] : '';
  return (first + last).toUpperCase();
}

// normalizovaný klíč "jméno příjmení" bez titulů/diakritiky/velikosti písmen -
// pro spárování jmen napříč zdroji, které titul zapisují jinak (s/bez čárky
// před titulem za jménem apod.), viz jednani/README.md "Jmenovité obsazení"
function jNameKey(name){
  const parts = (name || '').split(/[\s,]+/).filter(p => p && !J_TITLE_RE.test(p));
  return jNorm(parts.join(' '));
}

// ===== Avatary účasti na jednání (sdílí Jednání a Usnesení) =====
let PEOPLE_PHOTOS = {};  // jNameKey(jméno) -> URL fotky, z lide/people.json
let PEOPLE_GENDER = {};  // jNameKey(jméno) -> 'm' / 'f', z lide/people.json (skloňování)
let PEOPLE_IDS = {};     // jNameKey(jméno) -> id osoby (odkaz na /lide/<id>.html)
let PEOPLE_FUNKCE = {};  // id osoby -> funkce do bubliny odkazu na profil (jSetFunkce)
// jNameKey -> osoba; kromě dnešního jména i pod dřívějším příjmením (`former_last_names`), které stojí
// ve starších zápisech. Dřívější jméno nikdy nepřebije někoho, kdo se tak jmenuje dnes.
function jPeopleByKey(people){
  const podle = {};
  const klic = (p, prijmeni) => jNameKey([p.first_name, prijmeni].filter(Boolean).join(' '));
  people.forEach(p => { const k = klic(p, p.last_name); if (k) podle[k] = p; });
  const drive = {};
  people.forEach(p => (p.former_last_names || []).forEach(ln => {
    const k = klic(p, ln);
    if (!podle[k]) drive[k] = p;
  }));
  return Object.assign(podle, drive);
}
function jSetPeople(people){
  // stejné jméno může mít víc osob („ml.“ a „st.“ klíč nerozlišuje) - fotku dá ta, která ji má
  const zapis = (key, p) => {
    if (p.gender) PEOPLE_GENDER[key] = p.gender;
    // photos je řazené nejnovější první (§3.7 SPEC.md) - vždy ta aktuální
    if (p.photos && p.photos.length) PEOPLE_PHOTOS[key] = p.photos[0].url;
  };
  const dnesni = new Set();
  people.forEach(p => {
    const key = jNameKey([p.first_name, p.last_name].filter(Boolean).join(' '));
    dnesni.add(key);
    zapis(key, p);
  });
  Object.entries(jPeopleByKey(people)).forEach(([key, p]) => { if (!dnesni.has(key)) zapis(key, p); });
  // odkaz na profil: u shodných jmen vyhrává jediný profil s fotkou (stejný jako u avataru), jinak se neodkazuje
  const podleJmena = {};
  people.forEach(p => {
    const key = jNameKey([p.first_name, p.last_name].filter(Boolean).join(' '));
    (podleJmena[key] = podleJmena[key] || []).push(p);
  });
  Object.entries(jPeopleByKey(people)).forEach(([key, p]) => {
    const shodni = podleJmena[key] || [p];
    const sFotkou = shodni.filter(x => x.photos && x.photos.length);
    const vybrany = shodni.length === 1 ? shodni[0] : sFotkou.length === 1 ? sFotkou[0] : null;
    if (vybrany) PEOPLE_IDS[key] = vybrany.id;
  });
}

// hlavní funkce každé osoby z lide/affiliations.json: aktuální (jako na kartě v Lidech, mandát
// zastupitele má přednost před vedením organizace), jinak poslední skončená s předponou „Dříve:“;
// bez známého data konce se netvrdí, že skončila, jen že konec není známý
function jSetFunkce(affs){
  const vaha = a => a.role_type === 'zastupitel' ? pcTlRank('vedeni-organizace') - 0.5 : pcTlRank(a.role_type);
  const konec = a => pcDateKey(a.to || a.from);
  const podle = {};
  (affs || []).forEach(a => { if (a.role_type !== 'kandidatka') (podle[a.person_id] = podle[a.person_id] || []).push(a); });
  PEOPLE_FUNKCE = {};
  Object.entries(podle).forEach(([id, vazby]) => {
    const aktivni = vazby.filter(pcActive).sort((x, y) => vaha(x) - vaha(y))[0];
    const a = aktivni || vazby.sort((x, y) => konec(y).localeCompare(konec(x)) || vaha(x) - vaha(y))[0];
    PEOPLE_FUNKCE[id] = aktivni ? pcRoleLabel(a.role) : a.to ? 'Dříve: ' + a.role : pcRoleLabel(a.role) + ' (konec neznámý)';
  });
}

// `odkaz` = avatar vede na profil osoby v Lidech (jen když je osoba známá)
function jAvatarHtml(name, extraClass, title, odkaz){
  const photo = PEOPLE_PHOTOS[jNameKey(name)];
  const cls = extraClass ? ' ' + extraClass : '';
  const id = odkaz && PEOPLE_IDS[jNameKey(name)];
  const vnitrek = jAvatarHtmlBez(name, extraClass, title);
  return id ? `<a class="av-odkaz" href="${jWithBase('/lide/' + id + '.html')}">${vnitrek}</a>` : vnitrek;
}
function jAvatarHtmlBez(name, extraClass, title){
  const photo = PEOPLE_PHOTOS[jNameKey(name)];
  const cls = extraClass ? ' ' + extraClass : '';
  return photo
    ? `<img class="av-img${cls}" src="${jWithBase(photo)}" alt="${jEscapeHtml(name)}" title="${jEscapeHtml(title)}" loading="lazy">`
    : `<span class="av-init${cls}" style="background:#5B5347;" title="${jEscapeHtml(title)}">${jInitials(name)}</span>`;
}

// avatar ve stejném provedení jako na kartách jednání na Domů (.banner-av, viz _avatar_html v build.py)
function jBannerAvatarHtml(name, extraClass, title, odkaz){
  const photo = PEOPLE_PHOTOS[jNameKey(name)];
  const id = odkaz && PEOPLE_IDS[jNameKey(name)];
  const vnitrek = photo
    ? `<img src="${jWithBase(photo)}" alt="${jEscapeHtml(name)}" loading="lazy" width="56" height="56">`
    : `<span class="banner-av-init" aria-hidden="true">${jInitials(name)}</span>`;
  const cls = 'banner-av' + (extraClass ? ' banner-av--absent' : '');
  const t = jEscapeHtml(title);
  return id
    ? `<a class="${cls}" href="${jWithBase('/lide/' + id + '.html')}" title="${t}" aria-label="${t}">${vnitrek}</a>`
    : `<span class="${cls}" title="${t}" aria-label="${t}">${vnitrek}</span>`;
}

function jAttendanceAvatarsHtml(m, odkazy, banner){
  const avatar = banner ? jBannerAvatarHtml : jAvatarHtml;
  const a = m.attendance;
  if (!a || (!a.present_names && !a.absent_names)) return '';
  const leftAt = {}, arrivedAt = {};
  (a.left_early || []).forEach(x => { leftAt[x.name] = x.time; });
  (a.arrived_late || []).forEach(x => { arrivedAt[x.name] = x.time; });
  const present = (a.present_names || []).map(n => {
    const extra = [arrivedAt[n] ? `${jPrisel(n)} v ${arrivedAt[n]}` : '', n in leftAt ? `${jOdesel(n)}${leftAt[n] ? ` v ${leftAt[n]}` : ' během jednání'}` : '']
      .filter(Boolean).join(', ');
    return avatar(n, '', extra ? `${n} (${extra})` : n, odkazy);
  }).join('');
  const absent = (a.absent_names || []).map(x =>
    avatar(x.name, 'av-absent', `${x.name} (${x.note})`, odkazy)
  ).join('');
  if (!present && !absent) return '';
  const sep = present && absent ? `<span class="${banner ? 'banner-av-sep' : 'attendance-sep'}" aria-hidden="true"></span>` : '';
  return `${present}${sep}${absent}`;
}

// Jednání s účastí, jaká byla při hlasování o usnesení `r`: úvodní prezence upravená o příchody a odchody (attendance.changes),
// které zápis zaznamenal před tímto usnesením (`po_usneseni` = číslo posledního usnesení před změnou; bez něj změna
// předchází prvnímu usnesení). Nepřijatý návrh, který nemá číslo usnesení, zůstává s úvodní prezencí.
function jJednaniPriUsneseni(m, r){
  const a = m && m.attendance;
  if (!a || !a.changes || !a.changes.length || !r || r._nepr) return m;
  const cislo = n => { const x = /^U[RZ]-(\d+)-/.exec(n || ''); return x ? Number(x[1]) : null; };
  const nr = cislo(r.n);
  if (nr == null) return m;
  let pritomni = (a.present_names || []).slice(), nepritomni = (a.absent_names || []).map(x => Object.assign({}, x));
  a.changes.forEach(z => {
    const nz = cislo(z.po_usneseni);
    if (nz != null && nz >= nr) return;
    const k = jNameKey(z.name);
    const jeTam = n => jNameKey(n) === k;
    if (z.event === 'odešel') {
      const i = pritomni.findIndex(jeTam);
      if (i >= 0) { nepritomni.push({name: pritomni[i], note: 'odešel'}); pritomni.splice(i, 1); }
    } else {
      const i = nepritomni.findIndex(x => jeTam(x.name));
      if (i >= 0) { pritomni.push(nepritomni[i].name); nepritomni.splice(i, 1); }
    }
  });
  return Object.assign({}, m, {attendance: Object.assign({}, a, {present_names: pritomni, absent_names: nepritomni})});
}

function jPrisel(name){
  const g = PEOPLE_GENDER[jNameKey(name)];
  return g === 'f' ? 'přišla' : g === 'm' ? 'přišel' : 'přišel/přišla';
}

function jOdesel(name){
  const g = PEOPLE_GENDER[jNameKey(name)];
  return g === 'f' ? 'odešla' : g === 'm' ? 'odešel' : 'odešel/odešla';
}

// kořenově-absolutní interní odkaz (z JSON dat, ne ze statického HTML) na
// nasazení, které běží na GitHub Pages subcestě (viz SITE_BASE_PATH ve
// scripts/build.py, window.SITE_BASE_PATH injektováno v templates/page.html)
function jWithBase(url){
  return (url && url.charAt(0) === '/') ? (window.SITE_BASE_PATH || '') + url : (url || '');
}

// ===== Vizitka osoby (person-detail) — sdílená komponenta =====
// Vznikla vytažením z content/lide.html (detail osoby v sekci Lidé), aby ji
// šlo znovu použít i mimo tu sekci — např. u jména v tabulce Jednání →
// Absence. Data (lide/people.json, organizations.json, affiliations.json)
// a rozhodnutí, kdy kartu otevřít/zavřít, zůstávají na volajícím; tady jen
// čisté formátování a vykreslení. Vstupem je vždy záznam osoby z people.json
// s dopočítaným `_timeline` (viz pcBuildTimeline níže).

const PC_TL_ORDER = ['starosta', 'mistostarosta', 'rada', 'vedeni-urad', 'vedeni-organizace', 'zastupitel', 'komise','zamestnanec', 'ucitel', 'vychovatel', 'asistent-pedagoga', 'provozni', 'trener', 'clen', 'kandidatka'];
// váha funkce v timeline detailu — od nejvýznamnější po nejobecnější
function pcTlRank(t){
  const i = PC_TL_ORDER.indexOf(t);
  return i === -1 ? PC_TL_ORDER.length : i;
}

function pcFullName(p){
  return [p.title_before, p.first_name, p.last_name, p.title_after].filter(Boolean).join(' ');
}
// Vizitky: u osob s `censor_surname` jen iniciála příjmení + chip „cenzura";
// data zůstávají celá, mění se jen vizuální výpis. Vrací HTML.
function pcDisplayNameHtml(p){
  if (!p.censor_surname) return jEscapeHtml(pcFullName(p));
  const ini = (p.last_name || '').trim().charAt(0);
  return jEscapeHtml([p.first_name, ini ? ini + '.' : ''].filter(Boolean).join(' ')) +
    ' <span class="stamp stamp-sm stamp-plain">cenzura</span>';
}
function pcPlainName(p){
  return [p.first_name, p.last_name].filter(Boolean).join(' ');
}
// Gramaticky správný tvar podle rodu osoby (přítomen/přítomna,
// zvolen/zvolena…) — jediné místo na webu, které vybírá mezi mužským
// a ženským tvarem, ať se nepíšou natvrdo mužské tvary jinde (viz
// lide/README.md § „České skloňování osob (gender)"). `p.gender` je
// "m"/"f" z people.json (SPEC.md §3.2); bez záznamu osoby (p je null/
// undefined, jméno se nepodařilo spárovat) padá na mužský tvar jako
// dosavadní výchozí chování.
function pcGendered(p, masc, fem){
  return (p && p.gender === 'f') ? fem : masc;
}
// "1. místostarosta (uvolněný)" → "1. místostarosta"; první písmeno velké
function pcRoleLabel(role){
  const t = (role || '').replace(/\s*\((?:ne)?uvolněný\)\s*$/i, '').trim();
  return t ? t.charAt(0).toUpperCase() + t.slice(1) : '';
}
function pcFormatDate(iso){
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || '');
  if (m) return `${Number(m[3])}. ${Number(m[2])}. ${m[1]}`;
  return /^\d{4}$/.test(iso || '') ? iso : (iso || '');
}
// řadicí klíč z data v mixu YYYY / YYYY-MM-DD; prázdné datum až nakonec
function pcDateKey(v){
  if (!v) return '0000-00-00';
  return /^\d{4}$/.test(v) ? v + '-01-01' : v;
}
// Kandidatura je jednorázová událost, ne trvající stav. V datech má
// current: true a to: null, takže by se v timeline vykreslila jako
// „– dosud" a vyskočila nad skutečné, dávno ukončené funkce. Pro zobrazení
// a řazení ji proto za aktivní nepovažujeme.
function pcActive(a){
  return !!a.current && a.role_type !== 'kandidatka';
}
// období vazby lidsky; rozlišuje „trvá" od „konec neznámý"
function pcRange(a){
  const from = a.from ? pcFormatDate(a.from) : '';
  if (a.role_type === 'kandidatka') return from ? `volby ${from}` : 'termín voleb neznámý';
  if (a.current) return from ? `${from} – dosud` : 'trvá, začátek neznámý';
  if (a.to) return from ? `${from} – ${pcFormatDate(a.to)}` : `do ${pcFormatDate(a.to)}`;
  return from ? `od ${from}, konec neznámý` : 'období neznámé';
}
// Telefon může nést víc čísel (kancelář a služební mobil), oddělovač „ · ".
// Každé dostane vlastní odkaz tel:, v href bez mezer.
const pcPhones = phone => (phone || '').split('·').map(x => x.trim()).filter(Boolean);
const pcTelHref = num => `tel:${jEscapeHtml(num.replace(/[^\d+]/g, ''))}`;
function pcPhoneLinks(phone){
  return pcPhones(phone)
    .map(num => `<a href="${pcTelHref(num)}">${jEscapeHtml(num)}</a>`)
    .join(' · ');
}
// ikonky na tlačítkách kontaktů ve vizitce
const PC_ICO_SVG = path => `<svg viewBox="0 0 16 16" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${path}</svg>`;
const PC_ICO_MAIL = PC_ICO_SVG('<rect x="1.75" y="3" width="12.5" height="10" rx="1.5"/><path d="M2.5 4.5 8 9l5.5-4.5"/>');
const PC_ICO_TEL = PC_ICO_SVG('<path d="M3.5 2h2.6l1.2 3.2-1.7 1.2a8.5 8.5 0 0 0 4 4l1.2-1.7L14 9.9v2.6a1.5 1.5 0 0 1-1.5 1.5C6.7 14 2 9.3 2 3.5A1.5 1.5 0 0 1 3.5 2z"/>');
// Zdroje osob, vazeb a organizací jsou v datech jen id z lide/sources.json
// (SPEC §3.8). Číselník se načte jednou přes pcLoadSources() — stránka ho
// přidá do svého Promise.all s people/affiliations/organizations.
const PC_SOURCES = {};
let PC_SOURCES_LOADING = null;
function pcLoadSources(){
  if (!PC_SOURCES_LOADING) {
    PC_SOURCES_LOADING = Promise.all([
      fetch('/lide/sources.json')
        .then(r => { if (!r.ok) throw new Error('sources.json: HTTP ' + r.status); return r.json(); })
        .then(doc => { Object.assign(PC_SOURCES, doc.sources || {}); }),
      jLoadRefs()
    ]).then(() => PC_SOURCES);
  }
  return PC_SOURCES_LOADING;
}

// ===== Zmínky jednání a Pečeckých novin v textu -> odkazy =====
// Pravidlo webu: zmínka je vždy odkaz přímo na text ve větě. jLinkRefs()
// bere už escapovaný HTML text a obalí: "ZM 6/2026", "RM 14. 11. 2022",
// "Pečecké noviny 12/2018[, s. 3]", "UR-288-32/26" (usnesení -> jednání). Mapy se načtou v jLoadRefs() (volá ji
// pcLoadSources); co se nenajde, zůstane prostým textem.
const J_REFS = {meet: {}, dates: {}, issues: {}};   // meet['ZM 6/2026'] = ISO; dates['RM 2022-11-14'] = true
let J_REFS_LOADING = null;
// jednani = nepovinný Promise s údaji {meetings: [{type, number, date}]} (jinak se stáhne jednani/seznam/odkazy.json)
// Jednání Rady a zastupitelstva s usneseními pro Usnesení, Úkoly a obrázek usnesení: roční soubory
// usneseni/seznam/usneseni-RRRR.json (generuje build; bez důvodových zpráv). Vrací {meetings} nejnovější první.
async function jNactiJednaniUsneseni(){
  const get = url => fetch(url).then(r => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); });
  const index = await get('/usneseni/seznam/index.json');
  const roky = await Promise.all(index.roky.map(r => get('/usneseni/seznam/' + r.soubor)));
  return {meetings: roky.flatMap(f => f.meetings)};
}
function jLoadRefs(jednani){
  if (!J_REFS_LOADING) {
    const pre = {Zastupitelstvo: 'ZM', Rada: 'RM'};
    J_REFS_LOADING = Promise.all([
      jednani || fetch('/jednani/seznam/odkazy.json').then(r => r.ok ? r.json() : null).catch(() => null),
      fetch('/noviny/issues.json').then(r => r.ok ? r.json() : null).catch(() => null)
    ]).then(([jed, nov]) => {
      ((jed && jed.meetings) || []).forEach(m => {
        const k = pre[m.type];
        if (!k) return;
        if (m.number) J_REFS.meet[k + ' ' + m.number + '/' + m.date.slice(0, 4)] = m.date;
        J_REFS.dates[k + ' ' + m.date] = true;
      });
      ((nov && nov.issues) || []).forEach(e => {
        const [y, a, b] = e.slug.split('-').map(Number);
        for (let mo = a; mo <= (b || a); mo++) J_REFS.issues[mo + '/' + y] = e.slug;
      });
    });
  }
  return J_REFS_LOADING;
}
const J_REF_RE = /\b(?:(ZM|RM) (?:(\d{1,2})\/(20\d\d)|(\d{1,2})\. (\d{1,2})\. (20\d\d))|Pečecké noviny (\d{1,2})\/((?:19|20)\d\d)(?:, (?:s|str)\. (\d+))?|(U[RZ])-\d+-(\d{1,2})\/(\d{2}))/g;
function jLinkRefs(html){
  return (html || '').replace(J_REF_RE, (all, kind, n, y, d, mo, y2, issue, iy, page, ures, un, uy) => {
    const meetHref = iso => `${jWithBase('/jednani/')}${iso}-${kind === 'ZM' || ures === 'UZ' ? 'zastupitelstvo' : 'rada'}/`;
    if (ures) {
      // usnesení UR-288-32/26 / UZ-35-6/26 -> jednání, na kterém bylo přijato
      kind = ures === 'UZ' ? 'ZM' : 'RM';
      const iso = J_REFS.meet[kind + ' ' + un + '/20' + uy];
      return iso ? `<a href="${meetHref(iso)}">${all}</a>` : all;
    }
    if (kind) {
      const iso = n ? J_REFS.meet[kind + ' ' + n + '/' + y]
        : (y2 + '-' + String(mo).padStart(2, '0') + '-' + String(d).padStart(2, '0'));
      if (!iso || (!n && !J_REFS.dates[kind + ' ' + iso])) return all;
      return `<a href="${meetHref(iso)}">${all}</a>`;
    }
    const slug = J_REFS.issues[issue + '/' + iy];
    if (!slug) return all;
    return `<a href="${jWithBase('/noviny/Data/PN%20' + iy + '/' + slug + '.pdf')}${page ? '#page=' + page : ''}" target="_blank" rel="noopener">${all}</a>`;
  });
}
function pcSourceLinks(sources){
  return (sources || []).map(s => typeof s === 'string' ? PC_SOURCES[s] : s)
    .filter(s => s && s.url)
    .map(s => `<a href="${jEscapeHtml(s.url)}" target="_blank" rel="noopener">${jEscapeHtml(s.label || s.url)} ↗</a>`)
    .join('');
}

// Holé adresy v textu zdroje (už escapovaném) — „ods.cz/…", „facebook.com/…",
// „volby/2018/…" — se změní na odkazy. U zkrácené adresy („…") vede odkaz
// jen na část před výpustkou.
function pcLinkUrls(html){
  return String(html)
    .replace(/(^|[\s(])(volby\/\d{4}\/[^\s)]+)/g, (m, pre, path) =>
      `${pre}<a href="${jWithBase('/' + path)}" target="_blank" rel="noopener">${path}</a>`)
    .replace(/(^|[\s(])((?:https?:\/\/)?(?:[a-z0-9-]+\.)+(?:cz|com|org|eu)(?:\/[^\s)]*)?)/gi, (m, pre, url) => {
      const href = url.split('…')[0].replace(/[.,;]+$/, '');
      const full = /^https?:/i.test(href) ? href : 'https://' + href;
      return `${pre}<a href="${full}" target="_blank" rel="noopener">${url}</a>`;
    });
}

// vazby dané osoby (affiliations) seřazené pro timeline v detailu — všechny
// události (funkce i kandidatury) podle data začátku od nejnovější, při shodě
// podle váhy funkce; každá vazba dostane
// rozvinutou organizaci (`_org`)
function pcBuildTimeline(personId, affs, orgById){
  return (affs || [])
    .filter(a => a.person_id === personId)
    .map(a => Object.assign({}, a, {_org: (orgById && orgById[a.organization_id]) || a._org || null}))
    .sort((x, y) =>
      pcDateKey(y.from).localeCompare(pcDateKey(x.from)) ||
      (pcTlRank(x.role_type) - pcTlRank(y.role_type)));
}

// id uskupení, za které byla osoba k danému dni zvolená/kandidovala: list_org z mandátu
// platného k datu, jinak nejnovější kandidátka s datem do `iso` (ne první v pořadí —
// lidé kandidovali napříč ročníky za různá uskupení)
function pcPartyIdAt(affs, personId, iso){
  const mine = (affs || []).filter(a => a.person_id === personId);
  const m = mine.find(a => a.role_type === 'zastupitel' && a.list_org !== undefined && a.from <= iso && (!a.to || a.to > iso));
  if (m) return m.list_org;
  const k = mine.filter(a => a.role_type === 'kandidatka' && a.from <= iso)
    .sort((x, y) => y.from.localeCompare(x.from))[0];
  return k ? k.organization_id : null;
}

// avatar osoby (fotka, nebo barevný kroužek s iniciálami) — pro kartičku
// v sekci Lidé (opts.ring = barva obrysu dle uskupení) i pro jednotlivý odkaz na osobu jinde na webu (menší, opts.size)
function pcAvatarHtml(p, opts){
  opts = opts || {};
  const size = opts.size || 64;
  const cls = opts.cls ? ' ' + opts.cls : '';
  const name = pcPlainName(p);
  // photos je řazené nejnovější první (lide/SPEC.md §3.7) — vždy ta aktuální
  const ring = opts.ring ? ` --ring:${jEscapeHtml(opts.ring)};` : '';
  const photo = (p.photos && p.photos.length) ? p.photos[0] : null;
  if (photo) {
    const url = jWithBase(photo.url);
    return `<img class="avatar${cls}" style="width:${size}px; height:${size}px;${ring}" src="${jEscapeHtml(url)}" alt="${jEscapeHtml(name)}" loading="lazy" width="${size}" height="${size}">`;
  }
  const color = '#5B5347';
  return `<div class="avatar-fallback${cls}" style="width:${size}px; height:${size}px; background:${jEscapeHtml(color)};${ring}" aria-hidden="true">${jInitials(pcFullName(p))}</div>`;
}

// Nápověda „?“ (.help-tip): na počítači se ukáže po najetí nebo zaostření (CSS),
// klepnutím se otevře a zavře i na mobilu. Klik jinam nebo Esc ji zavře.
function jCloseHelpTips(keep){
  let closed = false;
  document.querySelectorAll('.help-tip-btn[aria-expanded="true"]').forEach(b => {
    if (b !== keep) { b.setAttribute('aria-expanded', 'false'); closed = true; }
  });
  return closed;
}
document.addEventListener('click', e => {
  const t = e.target.closest ? e.target : null;
  if (t && t.closest('.help-tip-text')) return;
  const btn = t && t.closest('.help-tip-btn');
  jCloseHelpTips(btn);
  if (btn) btn.setAttribute('aria-expanded', String(btn.getAttribute('aria-expanded') !== 'true'));
});
// registruje se dřív než Esc stránky osoby — otevřená nápověda se zavře jako první
document.addEventListener('keydown', e => {
  if (e.key !== 'Escape') return;
  const focused = document.activeElement && document.activeElement.closest('.help-tip');
  const closed = jCloseHelpTips();
  if (focused) document.activeElement.blur();
  if (closed || focused) e.stopImmediatePropagation();
});

// plná vizitka osoby — stejná karta jako v detailu sekce Lidé.
// opts:
//   id            - DOM id kořenového elementu (výchozí `person-detail-<id>`)
//   page          - samostatná stránka osoby: jméno jako nadpis, bez „zavřít"
//   subtitle      - (jen page) řádek pod jménem
//   avatar        - (jen page) HTML avataru vedle jména
//   closeAttr     - data-atribut na tlačítku „zavřít", který si přečte volající JS
//   orgHrefPrefix - prefix před `#lide/uskupeni/<id>` v odkazu na uskupení;
//                   mimo stránku /lide/ musí vést celou cestou (jWithBase('/lide/'))
// Vazba může nést předvykreslené `_extraHtml` (už escapované HTML), které se
// vloží pod poznámku — Lidé tam dávají účast na jednáních výborů.
function pcDetailHtml(p, opts){
  opts = opts || {};
  const closeAttr = opts.closeAttr || 'data-person-detail-close';
  const orgHrefPrefix = opts.orgHrefPrefix || '';
  const timeline = p._timeline || [];

  const items = timeline.map(a => {
    const org = a._org;
    const orgHtml = org
      ? `<a href="${orgHrefPrefix}#lide/uskupeni/${encodeURIComponent(org.id)}">${jEscapeHtml(org.name)}</a>`
      : '—';
    const src = pcSourceLinks(a.sources);
    return `
        <li class="tl-item ${pcActive(a) ? 'tl-item--current' : 'tl-item--past'}">
          <span class="tl-role">${jEscapeHtml(pcRoleLabel(a.role))}</span>
          <span class="tl-org">· ${orgHtml}</span>
          <span class="tl-range">${jEscapeHtml(pcRange(a))}${a.verified ? '' : ' · neověřeno'}</span>
          ${a.note ? `<p class="tl-note">${jLinkRefs(jEscapeHtml(a.note))}</p>` : ''}
          ${a._extraHtml || ''}
          ${src ? `<p class="tl-src">${src}</p>` : ''}
        </li>`;
  }).join('');

  // Povolání je sebedeklarace z volebních podkladů, ne ověřený současný stav —
  // proto pole s ročníkem u každé položky (lide/SPEC.md §3.6c).
  const occSources = [...new Set((p.occupations || []).map(o => o.source).filter(Boolean))];
  const occTipId = `occ-tip-${opts.id || p.id}`;
  const occupation = (p.occupations || []).length
    ? `<p class="detail-bio detail-occ"><span class="occ-label">Povolání</span> ` +
      p.occupations.map((o, i) =>
        `${jEscapeHtml(o.value)} ` +
        (i === p.occupations.length - 1 ? '<span class="occ-end">' : '') +
        `<span class="occ-note">(${jEscapeHtml(String(o.year))})</span>`
      ).join(' · ') +
      ` <span class="help-tip"><button type="button" class="help-tip-btn" aria-label="Odkud je údaj o povolání" aria-expanded="false" aria-describedby="${jEscapeHtml(occTipId)}">?</button>` +
      `<span class="help-tip-text" role="tooltip" id="${jEscapeHtml(occTipId)}">` +
      `Povolání si kandidát vyplňuje sám pro kandidátní listinu do komunálních voleb. Rok v závorce říká, ze kterých voleb údaj je. ` +
      `Údaj je opsaný, jak ho kandidát uvedl. Neověřuje se a od voleb se mohl změnit.` +
      (occSources.length ? `<span class="help-tip-src">Zdroje: ${occSources.map(jEscapeHtml).join('; ')}.</span>` : '') +
      `</span></span></span></p>`
    : '';

  const contacts = [
    p.email ? `<a class="contact-btn" href="mailto:${jEscapeHtml(p.email)}">${PC_ICO_MAIL}${jEscapeHtml(p.email)}</a>` : '',
    ...pcPhones(p.phone).map(num =>
      `<a class="contact-btn" href="${pcTelHref(num)}">${PC_ICO_TEL}${jEscapeHtml(num)}</a>`)
  ].filter(Boolean).join('');

  // zdroj osoby, který už je uvedený u některé události v timeline, se nezopakuje
  // (porovnává se podle odkazu, ne podle id — různá id mohou vést na stejnou adresu)
  const srcUrl = s => { const o = typeof s === 'string' ? PC_SOURCES[s] : s; return (o && o.url) || String(s); };
  const shown = new Set();
  timeline.forEach(a => (a.sources || []).forEach(s => shown.add(srcUrl(s))));
  const ownSources = (p.sources || []).filter(s => !shown.has(srcUrl(s)));

  const meta = [
    p.verified ? `<span class="stamp">ověřeno</span> ${jEscapeHtml(pcFormatDate(p.verified))}` : '',
    pcSourceLinks(ownSources)
  ].filter(Boolean).join(' · ');

  // víc fotek na osobu (lide/SPEC.md §3.7) — všechny, ne jen ta aktuální na kartičce
  const photosHtml = (p.photos || []).length
    ? `<p class="detail-meta">Fotografie: ${p.photos.map(ph =>
        `${jEscapeHtml(String(ph.year))} — ${jLinkRefs(pcLinkUrls(jEscapeHtml(ph.photo_source || '')))}`
      ).join(' · ')}</p>`
    : '';

  const former = (p.former_last_names || []).length
    ? ` <span class="occ-note">dříve ${jEscapeHtml(p.former_last_names.join(', '))}</span>`
    : '';
  // na samostatné stránce je jméno nadpisem; jinde odkazuje na tu stránku
  const head = opts.page
    ? `<div class="detail-head detail-head--page">
          ${opts.avatar || ''}
          <div>
            <h2 class="detail-title display">${pcDisplayNameHtml(p)}${former}</h2>
            ${opts.subtitle ? `<p class="detail-roles">${jEscapeHtml(opts.subtitle)}</p>` : ''}
          </div>
        </div>`
    : `<div class="detail-head">
          <span class="detail-name"><a href="${jWithBase('/lide/' + encodeURIComponent(p.id) + '.html')}">${pcDisplayNameHtml(p)}</a>${former}</span>
          <button type="button" class="detail-close" ${closeAttr}>zavřít ✕</button>
        </div>`;

  return `
      <div class="person-detail${opts.page ? ' person-detail--page' : ''}" id="${jEscapeHtml(opts.id || ('person-detail-' + p.id))}">
        ${head}
        ${p.bio ? `<p class="detail-bio detail-lead">${jLinkRefs(jEscapeHtml(p.bio))}</p>` : ''}
        ${occupation}
        ${contacts ? `<p class="detail-bio detail-contacts">${contacts}</p>` : ''}
        <ul class="timeline">${items || '<li class="tl-item tl-item--past">Žádná doložená vazba.</li>'}</ul>
        ${meta ? `<p class="detail-meta">${meta}</p>` : ''}
        ${photosHtml}
      </div>`;
}

// ----- Výsledek usnesení (přesunuto z content/jednani.html, sdílí Jednání a Usnesení) -----
// ===== Jak jednání dopadlo: klasifikace usnesení podle úvodního slovesa =====
// Řádky bez konkrétní shody (výjimečné/nestandardní formulace) badge nedostanou.
// JS \b je definované jen na ASCII [A-Za-z0-9_] — u slov končících na
// diakritiku (á, í, é...) proto \b za posledním písmenem chybně "neplatí"
// (obě sousední pozice bere jako "non-word"), takže vzory jako \bukládá\b
// na reálný text nikdy nesednou. Boundary proto stavíme ručně přes
// Unicode-aware lookaround (\p{L}\p{N}_), ne přes \b.
function jWordRe(alt){
  return new RegExp('(?<![\\p{L}\\p{N}_])(?:' + alt + ')(?![\\p{L}\\p{N}_])', 'iu');
}
const J_OUTCOME_PATTERNS = [
  [jWordRe('neschvaluje'), 'Neschváleno', 'zamitnuto'],
  [jWordRe('nedoporučuje'), 'Nedoporučeno', 'zamitnuto'],
  [jWordRe('nesouhlasí'), 'Nesouhlasí', 'zamitnuto'],
  [jWordRe('nenavrhuje'), 'Nenavrženo', 'zamitnuto'],
  [jWordRe('nebere na vědomí'), 'Nevzato na vědomí', 'zamitnuto'],
  [jWordRe('zamítá|zamítla|zamítl'), 'Zamítnuto', 'zamitnuto'],
  [jWordRe('odmítá'), 'Odmítnuto', 'zamitnuto'],
  [jWordRe('odvolává'), 'Odvoláno', 'zamitnuto'],
  [jWordRe('ruší'), 'Zrušeno', 'zamitnuto'],
  [jWordRe('revokuje'), 'Revokuje', 'probiha'],
  [jWordRe('doporučuje'), 'Doporučeno', 'probiha'],
  [jWordRe('ukládá'), 'Uloženo', 'probiha'],
  [jWordRe('bere na vědomí'), 'Vzato na vědomí', 'probiha'],
  [jWordRe('schvaluje|schváluje'), 'Schváleno', 'hotovo'],
  [jWordRe('souhlasí'), 'Souhlasí', 'hotovo'],
  [jWordRe('vydává'), 'Vydáno', 'hotovo'],
  [jWordRe('udílí|uděluje'), 'Uděleno', 'hotovo'],
  [jWordRe('povoluje'), 'Povoleno', 'hotovo'],
  [jWordRe('vyhlašuje|vyhlášuje'), 'Vyhlášeno', 'hotovo'],
  [jWordRe('jmenuje'), 'Jmenováno', 'hotovo'],
  [jWordRe('pověřuje'), 'Pověřeno', 'hotovo'],
  [jWordRe('svěřuje'), 'Svěřeno', 'hotovo'],
  [jWordRe('stanovuje|stanoví'), 'Stanoveno', 'hotovo'],
  [jWordRe('mění'), 'Změněno', 'hotovo'],
  [jWordRe('projednala|projednal'), 'Projednáno', 'hotovo'],
  [jWordRe('navrhuje'), 'Navrženo', 'hotovo'],
  [jWordRe('rozhoduje|rozhodlo|rozhodla'), 'Rozhodnuto', 'hotovo'],
  [jWordRe('předkládá'), 'Předloženo', 'probiha'],
];
// Rozhoduje sloveso, které je v textu první („schvaluje … a ruší se“ = Schváleno).
// „Projednala“ a „předkládá“ jen uvozují vlastní výsledek („… projednala a nedoporučuje“),
// platí proto jen tehdy, když v textu jiné sloveso není.
const J_OUTCOME_UVODNI = ['Projednáno', 'Předloženo'];
function jClassifyOutcome(text){
  const t = text || '';
  let best = null;
  for (const [re, label, cls] of J_OUTCOME_PATTERNS) {
    const m = re.exec(t);
    if (!m) continue;
    const uvodni = J_OUTCOME_UVODNI.includes(label);
    if (best === null || (best.uvodni && !uvodni) || (best.uvodni === uvodni && m.index < best.index))
      best = {label, cls, index: m.index, uvodni};
  }
  // usnesení o více částech: „I. bere na vědomí … III. vydává“ — rozhoduje část, která něco schvaluje nebo vydává
  if (best && best.label === 'Vzato na vědomí') {
    const cast = J_OUTCOME_CAST_RE.exec(t);
    if (cast) return {label: cast[1].toLowerCase() === 'vydává' ? 'Vydáno' : 'Schváleno', cls: 'hotovo'};
  }
  return best && {label: best.label, cls: best.cls};
}
const J_OUTCOME_CAST_RE = /(?<![\p{L}\p{N}_])(?:[IVX]+|\d)\.\s*(schvaluje|vydává)(?![\p{L}\p{N}_])/iu;

// "Rada města revokuje usnesení UR-228-24/26 ..." → vytáhne cílové číslo usnesení
const J_REVOKE_TARGET_RE = /revokuje\s+(?:své\s+)?(?:usnesení\s+)?(?:č(?:íslo|\.)?\s*)?((?:UZ|UR)-\d+-\d+\/\d{2,4})/gi;
function jRevokeTargets(text){
  const t = text || '';
  const out = [];
  let m;
  J_REVOKE_TARGET_RE.lastIndex = 0;
  while ((m = J_REVOKE_TARGET_RE.exec(t))) out.push(m[1].toUpperCase());
  return out;
}
function jOutcomeBadgeHtml(r){
  let html = '';
  if (r._outcome) html += `<span class="tag res-outcome ${r._outcome.label === 'Revokuje' ? 'revokovano' : r._outcome.cls}">${jEscapeHtml(r._outcome.label)}</span>`;
  if (r._revokedBy) html += `<span class="tag res-outcome revokovano" title="Revokováno usnesením ${jEscapeHtml(r._revokedBy)}">Revokováno</span>`;
  return html;
}

// ----- Odkazy na parcely (přesunuto z content/jednani.html, sdílí Jednání a Usnesení) -----
let PARCEL_URLS = {};  // číslo parcely -> URL, jednani/parcely-odkazy.json
// ===== Prolinkování zmínek o parcelách na detail na Nahlížení do KN (VDP) =====
// Mapování „č. parc. NNNN(/NNN)“ -> URL generuje jednani/scripts/update-pozemky.py
// do jednani/parcely-odkazy.json (katastr-přesné dohledání přes vdp.cuzk.gov.cz;
// číslo, u kterého skript zjistil kolizi mezi víc katastry nebo katastr vůbec neurčil,
// se do mapy nepřidává, takže tu zůstane nepodlinkované — bezpečnější, než odkázat na
// špatnou parcelu). Prolinkuje číslo hned za „parc“ („č. parc. 1680“, „č.parc.1595“, „parc. 348/3“) a další
// čísla výčtu, která na něj navazují čárkou nebo „a“ a mají lomítko („parc. 355 a 342/37“). Číslo bez
// lomítka se ve výčtu nebere (může to být číslo popisné nebo částka), stejně tak zlomek před „podíl“.
// Stejné pravidlo má update-pozemky.py (PARC_LIST_RE) a _odkaz_parcely() v scripts/build.py.
const J_PARC_RE = /(parc\.?\s*)(\d{1,5}(?:\/\d{1,3})?)((?:\s*(?:,|a(?!\p{L}))\s*(?:č\.\s*)?\d{1,5}\/\d{1,3}(?![\d\/])(?!\s*(?:ideál|id\.|podíl|spoluvlast|z\s+celku)))*)/giu;
function jLinkParcely(escapedHtml){
  if (!escapedHtml || !PARCEL_URLS || !Object.keys(PARCEL_URLS).length) return escapedHtml;
  const odkaz = num => {
    const url = PARCEL_URLS[num];
    return url ? `<a href="${url}" target="_blank" rel="noopener" title="Detail parcely ${num} na Nahlížení do KN (VDP) ↗">${num}</a>` : num;
  };
  return escapedHtml.replace(J_PARC_RE, (whole, pred, prvni, dalsi) => pred + odkaz(prvni) + dalsi.replace(/\d{1,5}\/\d{1,3}/g, odkaz));
}

// podobnost dvou textů 0–1 (shoda, obsažení, jinak bigramy) — párování usnesení s body programu
const J_CLEAN_CACHE = new Map();
function jTextClean(s){
  let c = J_CLEAN_CACHE.get(s);
  if (c === undefined) J_CLEAN_CACHE.set(s, c = jNorm(s || '').replace(/[^a-z0-9\s]/g, ' ').replace(/\s+/g, ' ').trim());
  return c;
}
function jTextSim(a, b){
  const na = jTextClean(a), nb = jTextClean(b);
  if (!na || !nb) return 0;
  if (na === nb) return 1;
  if (na.includes(nb) || nb.includes(na)) return 0.9;
  const bigrams = s => { const arr = []; for (let i = 0; i < s.length - 1; i++) arr.push(s.slice(i, i + 2)); return arr; };
  const ba = bigrams(na), bb = bigrams(nb);
  if (!ba.length || !bb.length) return 0;
  const counts = {};
  bb.forEach(g => counts[g] = (counts[g] || 0) + 1);
  let matches = 0;
  ba.forEach(g => { if (counts[g] > 0) { matches++; counts[g]--; } });
  return (2 * matches) / (ba.length + bb.length);
}

// Text usnesení s vytučněným rozhodnutím („Rada města schvaluje“, „ukládá“, …)
// a peněžními částkami. Jen při vykreslení — text v datech zůstává doslovný.
// Úvod věty = orgán + sloveso. Počítá i s překlepy v podkladech („R ada“, „Zastupitelstvu města schváluje“).
const J_RES_VERB = /^(\s*(?:R\s?ada|Z\s?astupitelstv[ou]|RM|ZM)(?:\s+měst[a]?)?(?:\s+Pečky)?(?:\s+po\s+projednání)?\s+(?:se\s+rozhodla|nebude\s+podávat|bude\s+informovat|trvá\s+na|bere\s+na\s+vědomí|(?:ne)?(?:schvaluje|schváluje|souhlásí|vyhlášuje|doporučuje|navrhuje|ukládá|revokuje|souhlasí|jmenuje|volí|stanovuje|stanoví|pověřuje|pověřuju|zamítá|odkládá|rozhoduje|rozhodl[ao]|žádá|vyhlašuje|určuje|odvolává|ruší|bere|vydává|svěřuje|předkládá|uděluje|povoluje|mění|projednal[ao]?|projednává|podmiňuje|podporuje|zmocňuje))(?!\p{L}))/u;
const J_RES_AMOUNT = /\d{1,3}(?:[ \u00a0.]\d{3})*(?:,\d{1,2})?[ \u00a0]?(?:Kč|,-)|\d+(?:,\d{1,2})?[ \u00a0]?(?:Kč|,-)/g;
function jResTextHtml(text){
  return jEscapeHtml(text || '')
    .replace(J_RES_VERB, '<strong>$1</strong>')
    .replace(J_RES_AMOUNT, '<strong>$&</strong>');
}

// číslo usnesení pro zobrazení: „UR-328-37/26“ → „Usnesení 328-37/26“
function jResLabel(n){
  return (n || '').replace(/^U[RZ]-/, 'Usnesení ');
}

// Úvodní část věty usnesení („Rada města schvaluje“, „Zastupitelstvo města bere na vědomí“…) = nadpis,
// zbytek věty = text. Bez úvodní části (návrhy bez znění apod.) je nadpis prázdný.
// Hranice volebních období mezi dvěma sousedními jednáními výpisu seřazeného od nejnovějšího: novější je
// z ustavujícího zasedání nebo po něm, starší před ním. Oddělovač tak stojí před ustavujícím zasedáním
// v časovém sledu. Sdílí ho Jednání a Usnesení; `obdobi` = pole obdobi z jednani/volebni-obdobi.json.
function jVolbyMezi(obdobi, novejsi, starsi){
  if (!novejsi) return [];
  return (obdobi || []).filter(o => o.volby && novejsi >= o.date && starsi < o.date).map(o => o.volby);
}
// ustavující zasedání = jednání zastupitelstva v den zapsaný v jednani/volebni-obdobi.json (obdobi[].date)
function jJeUstavujici(obdobi, m){
  return m.type === 'Zastupitelstvo' && (obdobi || []).some(o => o.date === m.date);
}
// štítek „Ustavující zasedání“ s nápovědou „co to je“ (Jednání i Usnesení); prázdné, když jednání ustavující není
function jUstavujiciHtml(obdobi, m){
  if (!jJeUstavujici(obdobi, m)) return '';
  const v = obdobi.find(o => o.date === m.date).volby;
  return `<span class="tag tag-ustavujici ustav-btn" role="button" tabindex="0" aria-expanded="false" aria-label="Ustavující zasedání: co to je" data-rok="${jEscapeHtml(v ? v.rok : '')}" data-termin="${jEscapeHtml(v ? v.termin : '')}">Ustavující zasedání<span class="ustav-q" aria-hidden="true">?</span></span>`;
}
// Nápověda je jedna pro celou stránku a leží v <body> s pevnou polohou, aby ji neořízl vodorovný pruh ani řádek
// jednání. Myší se ukáže po najetí, kliknutím (dotykem, klávesou Enter) zůstane otevřená; zavře ji klik jinam,
// Esc, posun stránky nebo změna velikosti okna.
(function(){
  if (typeof document === 'undefined') return;
  let box = null, btn = null, drzet = false, timer = null;
  function zavri(){
    clearTimeout(timer);
    if (btn) btn.setAttribute('aria-expanded', 'false');
    if (box) box.remove();
    box = btn = null; drzet = false;
  }
  function otevri(b){
    if (b === btn) { clearTimeout(timer); return; }
    zavri();
    btn = b;
    const rok = b.dataset.rok, termin = b.dataset.termin;
    box = document.createElement('div');
    box.className = 'ustav-help'; box.id = 'ustav-help'; box.setAttribute('role', 'note');
    box.innerHTML = '<p><strong>Ustavující zasedání</strong> je první jednání nově zvoleného zastupitelstva po komunálních volbách. Zastupitelé na něm skládají slib a volí starostu, místostarosty a radu města.</p>'
      + (rok ? `<p>Toto zasedání se konalo po volbách <span style="white-space:nowrap">${jEscapeHtml(termin)}</span>.</p><p><a href="${jWithBase('/volby/' + rok + '/')}">Volby ${jEscapeHtml(rok)}: kandidáti a výsledky</a></p>` : '');
    document.body.appendChild(box);
    b.setAttribute('aria-expanded', 'true'); b.setAttribute('aria-describedby', 'ustav-help');
    const r = b.getBoundingClientRect(), sirka = document.documentElement.clientWidth;
    box.style.left = Math.max(16, Math.min(r.left, sirka - box.offsetWidth - 16)) + 'px';
    const pod = r.bottom + 8;
    box.style.top = (pod + box.offsetHeight > window.innerHeight - 8 ? Math.max(8, r.top - 8 - box.offsetHeight) : pod) + 'px';
    box.addEventListener('mouseenter', () => clearTimeout(timer));
    box.addEventListener('mouseleave', odjezd);
  }
  function odjezd(){ clearTimeout(timer); if (!drzet) timer = setTimeout(zavri, 200); }
  function prepni(b){
    if (b === btn && drzet) { zavri(); return; }
    otevri(b); drzet = true;
  }
  // zachytávací fáze: klik na štítek nesmí rozbalit řádek jednání pod ním
  document.addEventListener('click', e => {
    const b = e.target.closest('.ustav-btn');
    if (b) { e.stopPropagation(); e.preventDefault(); prepni(b); }
    else if (!e.target.closest('.ustav-help')) zavri();
  }, true);
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') zavri();
    else if ((e.key === 'Enter' || e.key === ' ') && e.target.closest && e.target.closest('.ustav-btn')) { e.preventDefault(); e.stopPropagation(); prepni(e.target.closest('.ustav-btn')); }
  }, true);
  const mys = matchMedia('(hover: hover)');
  document.addEventListener('mouseover', e => { const b = mys.matches && e.target.closest('.ustav-btn'); if (b) otevri(b); });
  document.addEventListener('mouseout', e => {
    const b = e.target.closest('.ustav-btn');
    if (b && b === btn && !b.contains(e.relatedTarget)) odjezd();
  });
  window.addEventListener('scroll', () => { if (box) zavri(); }, true);
  window.addEventListener('resize', zavri);
})();
function jVolbyOdkazHtml(v){
  return `<a href="${jWithBase('/volby/' + v.rok + '/')}" title="Volby ${jEscapeHtml(v.termin)}: kandidáti a výsledky v sekci Volby">Nové složení rady a zastupitelstva po volbách roku ${jEscapeHtml(v.rok)}</a>`;
}
// délka projednávání bodu: „4min“, „1h:05min“ (Jednání i Usnesení)
function jFormatItemTime(sec){
  const totalMin = Math.round(sec / 60);
  const h = Math.floor(totalMin / 60), m = totalMin % 60;
  return h > 0 ? `${h}h:${String(m).padStart(2, '0')}min` : `${m}min`;
}
// „Jednalo se 5 min“ u rozbaleného bodu v Jednání i na kartě v Usnesení; před „min“ pevná mezera
function jJednaloSeText(sec, nejdelsi){
  // bod kratší než půl minuty by se zaokrouhlil na „0 min“, proto sekundy
  const cas = sec < 30 ? `${Math.max(1, Math.round(sec))}\u00a0s` : jFormatItemTime(sec).replace(/min$/, '\u00a0min');
  return `Jednalo se ${nejdelsi ? '🔥 ' : ''}${cas}${nejdelsi ? ' (nejdelší bod jednání)' : ''}`;
}
// údaje ze zápisu k bodu, které nejsou důvodovou zprávou: kdo se vyjádřil a (u bodu o zapisovatelích) předsedající,
// zapisovatelé a podepisující osoby. Jména vedou na profil v Lidech, když ho osoba má. Prázdný řetězec bez údajů.
function jUcastBoduHtml(a){
  const radek = (popisek, jmena) => {
    const seznam = (Array.isArray(jmena) ? jmena : [jmena]).filter(Boolean);
    if (!seznam.length) return '';
    const odkazy = seznam.map(j => {
      const id = PEOPLE_IDS[jNameKey(j)];
      return id ? `<a href="${jWithBase('/lide/' + id + '.html')}">${jEscapeHtml(j)}</a>` : jEscapeHtml(j);
    }).join(', ');
    return `<div class="agenda-ucast-radek"><span>${popisek}:</span> ${odkazy}</div>`;
  };
  const html = radek('Předsedající', a && a.predsedajici)
    + radek(a && a.zapisovatele && a.zapisovatele.length > 1 ? 'Zapisovatelé' : 'Zapisovatel', a && a.zapisovatele)
    + radek('Zápis podepisují', a && a.podepisuji)
    + radek('Vyjádřili se', a && a.vyjadrili);
  return html;
}
// nejdéle projednávaný bod jednání (v Jednání i Usnesení má u času 🔥); jen když je měřených bodů víc než jeden
function jJeNejdelsiBod(m, a){
  const casy = (m.agenda || []).map(x => x.duration_seconds).filter(d => d != null);
  return !!a && a.duration_seconds != null && casy.length > 1 && a.duration_seconds === Math.max(...casy);
}
function jResSplit(text){
  const t = text || '', m = J_RES_VERB.exec(t);
  return m ? {head: m[1].replace(/\s+/g, ' ').trim(), rest: t.slice(m[0].length).replace(/^[\s:,]+/, '')} : {head: '', rest: t};
}
// ===== Detail usnesení: společný vzhled pro Jednání i Usnesení =====
// Odstavec, osoba s rolí, termín a hlasování se mění jen tady a v assets/styles.css („Detail usnesení“),
// ať obě stránky vypadají stejně.

// Text usnesení jako jeden odstavec: úvod věty („Rada města schvaluje“) tučně na žlutém pozadí a za ním zbytek.
// Zalomení hned za úvodem se nepřenáší; zůstane jen tam, kde po dvojtečce nebo před výčtem začíná nový řádek.
// `odkazy(text, jeZbytek)` = vlastní převod na HTML (odkazy, zvýraznění hledaných slov).
function jResOdstavecHtml(text, odkazy){
  const prevod = odkazy || ((t, jeZbytek) => jeZbytek ? jLinkParcely(jResTextHtml(t)) : jEscapeHtml(t));
  const sp = jResSplit(text);
  const zbytek = sp.rest ? prevod(sp.rest, true) : '';
  if (!sp.head) return zbytek ? `<div class="res-text">${zbytek}</div>` : '';
  const m = J_RES_VERB.exec(text), za = text.slice(m[0].length).match(/^[\s:,]*/)[0];
  const znak = za.includes(':') ? ':' : za.includes(',') ? ',' : '';
  const radek = za.includes('\n') && (znak === ':' || /^(\d+[.)]|[a-z]\)|[-–•])\s/i.test(sp.rest));
  return `<div class="res-text"><strong class="res-uvod">${prevod(sp.head, false)}</strong>${zbytek ? znak + (radek ? '\n' : ' ') + zbytek : ''}</div>`;
}
// text rozbaleného usnesení; `fallback` (HTML) je hlavička jen pro text bez rozpoznaného úvodu
function jResBodyHtml(text, fallback, stav){   // stav = HTML řádku se štítkem výsledku a zkráceným hlasováním na začátku bloku
  const hlavicka = !jResSplit(text).head && fallback ? `<div class="res-block-head">${fallback}</div>` : '';
  return `<div class="res-telo">${hlavicka}${jResOdstavecHtml(text)}${stav ? `<div class="res-stav">${stav}</div>` : ''}</div>`;
}
// osoba s rolí: avatar (bez fotky iniciály), vedle „Předkládá:“ / „Zodpovídá:“ a pod tím jméno;
// `odkaz` = jméno vede na profil v Lidech (jen když ho osoba má)
function jOsobaHtml(role, jmeno, odkaz){
  if (!jmeno) return '';
  const id = odkaz && PEOPLE_IDS[jNameKey(jmeno)];
  const text = jEscapeHtml(jmeno);
  const funkce = id && PEOPLE_FUNKCE[id] || 'Profil v sekci Lidé';
  const kdo = id ? `<a href="${jWithBase('/lide/' + id + '.html')}" title="${jEscapeHtml(funkce)}">${text}</a>` : text;
  return `<div class="res-osoba"><span class="people-avatars" aria-hidden="true">${jAvatarHtml(jmeno, '', jmeno)}</span><span>${role}:<br><strong>${kdo}</strong></span></div>`;
}
// chip s videem od času bodu stojí na řádku s předkladatelem vpravo (Jednání i Usnesení, řádek .agenda-pred)
function jBodVideoHtml(a){
  return a && a.video_url ? ` <a class="tag agenda-video-chip" href="${jEscapeHtml(a.video_url)}" target="_blank" rel="noopener" title="Video od začátku bodu na YouTube"><img src="/img/favicons/youtube-com.png" alt="" width="13" height="13" loading="lazy">Video</a>` : '';
}
// dva bloky po polovině šířky: „Zodpovídá“ s avatarem a „Termín“, pod jehož datem je na jednom řádku „Ukončeno“.
// `x` = záznam z usneseni/terminy.json: {z: zodpovídá, t: termín, i: ihned, u: ukončeno}
// U termínu „ihned“ se blok „Termín“ nezobrazuje vůbec, ani s „Ukončeno“.
function jTerminHtml(x){
  if (!x) return '';
  const datum = iso => { const [r, m, d] = (iso || '').split('-'); return r ? `${parseInt(d, 10)}. ${parseInt(m, 10)}. ${r}` : ''; };
  const casti = [];
  if (x.z) casti.push(jOsobaHtml('Zodpovídá', x.z));
  const cas = [];
  if (x.t && !x.i) {
    const rel = relBudouci(x.t);
    const chip = rel ? ` <span class="tag probiha fut-chip" data-date="${x.t}">${jEscapeHtml(rel)}</span>` : '';
    cas.push(`<span>Termín:</span><br><strong>${datum(x.t)}</strong>${chip}`);
  }
  if (x.u && !x.i) cas.push(`<span class="res-ukonceno">Ukončeno: <strong>${datum(x.u)}</strong></span>`);
  if (cas.length) casti.push(`<div>${cas.join('')}</div>`);
  return casti.length ? `<div class="res-termin">${casti.join('')}</div>` : '';
}

// Hlasování zastupitelstva (jsou jména) jako řádky „10 pro [avatary]“, „5 proti [avatary]“ a „5 zdrželi se / nepřítomní
// [avatary]“ (zdržení, nehlasující přítomní a nepřítomní jsou v jedné skupině, nepřítomní s průhledností).
// Vrací HTML řádků, nebo null bez jmen nebo bez docházky (jen Usnesení).
function jUcastSkupiny(m, r, names){
  const a = m && m.attendance;
  if (!names || !a || (!a.present_names && !a.absent_names)) return null;
  const pritomni = a.present_names || [], nepritomni = a.absent_names || [];
  const leftAt = {}, arrivedAt = {};
  (a.left_early || []).forEach(x => { leftAt[x.name] = x.time; });
  (a.arrived_late || []).forEach(x => { arrivedAt[x.name] = x.time; });
  const titul = n => {
    const extra = [arrivedAt[n] ? `${jPrisel(n)} v ${arrivedAt[n]}` : '', n in leftAt ? `${jOdesel(n)}${leftAt[n] ? ` v ${leftAt[n]}` : ' během jednání'}` : ''].filter(Boolean).join(', ');
    return extra ? `${n} (${extra})` : n;
  };
  const pro = names.pro || [], proti = names.proti || [], zdrzel = names.zdrzel || [];
  const hlasovali = new Set([...pro, ...proti, ...zdrzel]);
  const nehl = new Set(names.nehlasoval || []);
  const nehlasovali = [...nehl].concat(pritomni.filter(n => !hlasovali.has(n) && !nehl.has(n)));
  const nepNote = Object.fromEntries(nepritomni.map(x => [x.name, x.note]));
  const nepr = nepritomni.map(x => x.name).filter(n => !hlasovali.has(n) && !nehl.has(n));
  const av = (lide, absent) => lide.map(n => jAvatarHtml(n, absent ? 'av-absent' : '', absent && nepNote[n] ? `${n} (${nepNote[n]})` : titul(n), true)).join('');
  const radek = (popis, avatary) => `<div class="res-ucast-skupina"><span class="res-skupina-popis">${popis}</span><span class="people-avatars">${avatary}</span></div>`;
  const tvar = (n, jeden, dva, pet) => n === 1 ? jeden : n >= 2 && n <= 4 ? dva : pet;
  const radky = [];
  if (pro.length) radky.push(radek(`<strong>${pro.length}</strong> pro`, av(pro)));
  if (proti.length) radky.push(radek(`<strong>${proti.length}</strong> proti`, av(proti)));
  const druhy = [];   // [počet, tvar pro jednoho/2–4/5+, množné číslo do souhrnu]
  if (zdrzel.length) druhy.push([zdrzel.length, ['se zdržel', 'se zdrželi', 'se zdrželo'], 'zdrželi se']);
  if (nehlasovali.length) druhy.push([nehlasovali.length, ['nehlasoval', 'nehlasovali', 'nehlasovalo'], 'nehlasovali']);
  if (nepr.length) druhy.push([nepr.length, ['nepřítomen', 'nepřítomni', 'nepřítomno'], 'nepřítomní']);
  if (druhy.length) {
    const celkem = zdrzel.length + nehlasovali.length + nepr.length;
    const popis = druhy.length === 1 ? tvar(celkem, ...druhy[0][1]) : druhy.map(d => d[2]).join(' / ');
    radky.push(radek(`<strong>${celkem}</strong> ${popis}`, av(zdrzel) + av(nehlasovali) + av(nepr, true)));
  }
  return radky.length ? `<div class="res-ucast">${radky.join('')}</div>` : null;
}
// „5 pro, 0 proti, 1 se zdržel“ pro anonymní hlasování (rada): počty z zápisu, i nulové; neuvedený počet se vynechá
// zkrácené hlasování čistým textem: „5 pro, 0 proti, 0 se zdrželo“; počty z r.pro/proti/zdrzel, jinak z jmen hlasujících
function jPoctyHlasuKratce(r, names){
  const tvar = n => n === 1 ? 'se zdržel' : n >= 2 && n <= 4 ? 'se zdrželi' : 'se zdrželo';
  const p = (k, jm) => r[k] != null ? r[k] : (names && names[jm] ? names[jm].length : null);
  const pro = p('pro', 'pro'), proti = p('proti', 'proti'), zdrzel = p('zdrzel', 'zdrzel');
  const casti = [];
  if (pro != null) casti.push(`<strong>${pro}</strong> pro`);
  if (proti != null) casti.push(`<strong>${proti}</strong> proti`);
  if (zdrzel != null) casti.push(`<strong>${zdrzel}</strong> ${tvar(zdrzel)}`);
  return casti.join(', ');
}
function jPoctyHlasuText(r){
  const tvar = n => n === 1 ? 'se zdržel' : n >= 2 && n <= 4 ? 'se zdrželi' : 'se zdrželo';
  const casti = [];
  if (r.pro != null) casti.push(`<strong>${r.pro}</strong> pro`);
  if (r.proti != null) casti.push(`<strong>${r.proti}</strong> proti`);
  if (r.zdrzel != null) casti.push(`<strong>${r.zdrzel}</strong> ${tvar(r.zdrzel)}`);
  return casti.join(', ');
}
// Poznámka, když se údaje neshodují (jen Usnesení): zastupitelstvo — počty hlasů v zápisu jinak než jména, nebo hlasující
// uvedený mezi nepřítomnými; rada — součet hlasů jiný než počet přítomných podle docházky. Bez neshody ''.
function jHlasyPoznamka(m, r, names){
  const a = m && m.attendance;
  const pritomnych = a && a.present_names ? a.present_names.length : null;
  const duvody = [];
  if (names) {
    const kat = [['pro', 'pro'], ['proti', 'proti'], ['zdrzel', 'zdrželo se']];
    kat.forEach(([k, popis]) => { if (r[k] != null && r[k] !== (names[k] || []).length) duvody.push(`zápis uvádí ${r[k]} hlasů ${popis}, jmenovitě je jich ${(names[k] || []).length}`); });
    const nepr = new Set(((a && a.absent_names) || []).map(x => x.name));
    const spor = ['pro', 'proti', 'zdrzel'].flatMap(k => names[k] || []).filter(n => nepr.has(n));
    if (spor.length) duvody.push(`${spor.join(', ')} ${spor.length > 1 ? 'jsou' : 'je'} uveden${spor.length > 1 ? 'i' : ''} mezi hlasujícími i nepřítomnými`);
  } else if (pritomnych != null && r.pro != null) {
    const soucet = (r.pro || 0) + (r.proti || 0) + (r.zdrzel || 0);
    if (soucet !== pritomnych) duvody.push(`součet hlasů (${soucet}) neodpovídá počtu přítomných (${pritomnych})`);
  }
  return duvody.length ? `<div class="res-neshoda">Údaje se neshodují: ${duvody.join('; ')}.</div>` : '';
}
// Blok usnesení (Jednání i Usnesení), shora: šedý blok s textem (`src.telo` = jResBodyHtml()), pod ním malý
// štítek výsledku (`chip`), hlasování Pro / Proti / Zdrželi se (/ Nehlasovali), „Zodpovídá | Termín“
// (`src.termin` = jTerminHtml()) a řádek „Zdroj: …“ s ikonou sdílení. Vše pod textem je v obalech
// .res-detail; `src.sbaleno` je vykreslí skryté (sbalená karta v Usnesení ukazuje jen text a štítek).
// `names` = {pro, proti, zdrzel, nehlasoval} s jmény (jen zastupitelstvo); bez jmen (rada) jsou v řádcích
// jen počty. `src` = {url, label, share}: detail usnesení na
// mesto-pecky.usneseni.cz (text odkazu = označení usnesení), `meeting` = {url, label} zápis celého jednání
// tamtéž jako první odkaz (jen na stránce Usnesení) a odkaz na obrázek pro sociální sítě.
const J_OUTLINK_ICON = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 2.5h4.5V7M13.5 2.5 7 9M12 9.5v3a1 1 0 0 1-1 1H3.5a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1h3"/></svg>';
const J_SHARE_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12v7a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-7"/><path d="M16 6l-4-4-4 4"/><path d="M12 2v13"/></svg>';
function jVotesBlockHtml(r, names, chip, src){
  src = src || {};
  // `src.ucast` = jAttendanceAvatarsHtml(): účast na jednání pod hlasováním (jen Usnesení, Jednání ji má v záhlaví)
  // `src.skupiny` = jUcastSkupiny(): řádky „10 pro [avatary]“ místo řádků se jmény (zastupitelstvo); bez nich a s `src.ucast`
  // (rada) je jeden řádek „5 pro, 0 proti, 1 se zdržel“ s avatary účasti; `src.neshoda` = jHlasyPoznamka()
  const neshoda = src.neshoda || '';
  const title = chip ? `<div class="res-votes-title">${chip}</div>` : '';
  const venku = (url, label, title) => `<a href="${jEscapeHtml(url)}" target="_blank" rel="noopener"${title ? ` title="${jEscapeHtml(title)}"` : ''}>${jEscapeHtml(label)}${J_OUTLINK_ICON}</a>`;
  const odkazy = [
    src.meeting ? venku(src.meeting.url, src.meeting.label, 'Zápis z celého jednání na mesto-pecky.usneseni.cz') : '',
    src.url ? venku(src.url, src.label || 'mesto-pecky.usneseni.cz') : ''
  ].filter(Boolean).join(' · ');
  const zdroj = (odkazy || src.share) ? `<div class="res-votes-src"><span>${odkazy ? 'Zdroj: ' + odkazy : ''}</span>${src.share ? `<a class="res-share" href="${jEscapeHtml(src.share)}" title="Obrázek usnesení pro sociální sítě" aria-label="Sdílet usnesení jako obrázek">${J_SHARE_ICON}</a>` : ''}</div>` : '';
  const cast = html => html ? `<div class="res-detail${src.sbaleno ? ' u-vic" hidden' : '"'}>${html}</div>` : '';
  const pod = cast((src.termin || '') + zdroj);
  const blok = radky => `${src.telo || ''}<div class="res-votes">${title}${cast(radky + neshoda)}</div>${pod ? `<div class="res-pod">${pod}</div>` : ''}`;
  if (src.skupiny) return blok(src.skupiny);
  if (r.pro == null && !names) return blok('<div class="res-votes-row">hlasování zápis neuvádí</div>');
  if (!names && src.ucast) return blok(`<div class="res-ucast"><div class="res-ucast-skupina"><span class="res-skupina-popis">${jPoctyHlasuText(r)}</span><span class="people-avatars">${src.ucast}</span></div></div>`);
  const rows = [['pro', 'Pro'], ['proti', 'Proti'], ['zdrzel', 'Zdrželi se'], ['nehlasoval', 'Nehlasovali']].map(([k, label]) => {
    if (names) {
      const n = names[k] || [];
      if (k === 'nehlasoval' && !n.length) return '';
      return `<div class="res-votes-row"><strong>${label}:</strong> ${n.length ? n.map(jEscapeHtml).join(', ') : 'nikdo'}</div>`;
    }
    if (k === 'nehlasoval' || r[k] == null) return '';   // počet, který zápis neuvádí, se nevypisuje
    return `<span><strong>${label}:</strong> ${r[k]}</span>`;
  });
  // bez jmen (anonymní hlasování) jsou počty vedle sebe na jednom řádku
  return blok(names ? rows.join('') : `<div class="res-votes-row res-votes-pocty">${rows.join('')}</div>`);
}

// ===== Blok „multimedia“ u bodu jednání: video, audio, textový přepis =====
// Společné pro Jednání (rozbalený bod) a Usnesení (rozbalená karta usnesení ze zastupitelstva). Stránka nastaví
// jMmKontext(prvek) -> {m: jednání, a: bod programu}, kde prvek je kořen bodu (.agenda-item / .u-card), a přidá
// listener jAudioKlik na kontejner výpisu.
let jMmKontext = null;
let J_PREPISY = {};   // id jednání -> {číslo bodu: začátek ve videu (s)}, jednani/prepisy/body/zacatky.json
const J_TYPE_TO_HASH = {'Rada': 'rada', 'Zastupitelstvo': 'zastupitelstvo',
  'Finanční výbor': 'financni-vybor', 'Kontrolní výbor': 'kontrolni-vybor',
  'Sportovní komise': 'sportovni-komise', 'Kulturní komise': 'kulturni-komise',
  'Stavebně-dopravní komise': 'stavebni-komise', 'Pracovní skupina pro oslavy 100 let': 'pracovni-skupina',
  'Sbor pro občanské záležitosti': 'sbor', 'Školská rada': 'skolska-rada'};
function jSlugForMeeting(m){
  return (J_TYPE_TO_HASH[m.type] || 'rada') + '-' + m.date;
}
function jVideoUrl(m){ return (m.links && (m.links.youtube || m.links.livestream)) || ''; }
function jVideoId(m){
  const x = /(?:[?&]v=|youtu\.be\/|youtube\.com\/(?:live|embed)\/)([\w-]{11})(?![\w-])/.exec(jVideoUrl(m));
  return x ? x[1] : '';
}
const J_TEXT_IKONA = '<svg class="meeting-zvuk" viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="M9 13h6M9 17h6"/></svg>';
const J_ZVUK = '<svg class="meeting-zvuk" viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 5 6 9H2v6h4l5 4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7"/><path d="M19 5a10 10 0 0 1 0 14"/></svg>';
const J_ZVUK_PLNY = '<svg class="meeting-zvuk meeting-zvuk--plny" viewBox="0 0 24 24" width="13" height="13" fill="currentColor" aria-hidden="true"><path d="M3 9v6h4l5 4V5L7 9z"/><path d="M16.5 12a4.5 4.5 0 0 0-2.5-4v8a4.5 4.5 0 0 0 2.5-4z"/><path d="M14 3.2v2.1a7 7 0 0 1 0 13.4v2.1a9 9 0 0 0 0-17.6z"/></svg>';
const jAudioUrl = m => { const u = m && m.links && m.links.audio; return u && /\.mp3(?:[?#]|$)/i.test(u) ? u.replace(/#.*$/, '') : ''; };
let jAudio = null;   // {el, box, odkaz}: přehrávač, který právě nahrazuje některý odkaz (deklarováno zde, protože sbalení karty ho zavírá)

// Textový přepis bodu: text se stáhne až po prvním kliknutí, ze souboru jednani/prepisy/body/<id jednání>.json
const jPrepisZacatek = (m, a) => (J_PREPISY[jSlugForMeeting(m)] || {})[String(a.n)];
const jMaPrepis = (m, a) => jPrepisZacatek(m, a) != null;
const J_PREPIS_SOUBORY = {};
const jCasVidea = s => `${Math.floor(s / 3600)}:${String(Math.floor(s / 60) % 60).padStart(2, '0')}:${String(s % 60).padStart(2, '0')}`;
// odkaz „Video 0:16:50“ u rozbaleného bodu: čas začátku bodu ve videu. Přednost má údaj k videu ze zápisu
// (video_ts, jinak t= v adrese video_url); teprve když chybí, bere se začátek bodu podle přepisu
function jBodVideoOdkazHtml(a, m){
  let url = a.video_url, s = null, popis = 'Video od začátku bodu na YouTube';
  if (url) {
    const t = /[?&]t=(\d+)/.exec(url);
    s = a.video_ts != null ? Math.floor(a.video_ts) : t ? Number(t[1]) : null;
  } else {
    s = jPrepisZacatek(m, a);
    const id = jVideoId(m);
    if (s == null || !id) return '';
    url = `https://youtu.be/${id}?t=${s}`;
    popis = 'Video od začátku bodu na YouTube (čas určený podle přepisu)';
  }
  // data-t: začátek bodu v embedu téhož videa (stránka jednání s vloženým přehrávačem ho místo otevření YouTube přetočí, viz jVideoKlik)
  const idOdkazu = (/(?:[?&]v=|youtu\.be\/|youtube\.com\/(?:live|embed)\/)([\w-]{11})(?![\w-])/.exec(url) || [])[1];
  const dBodu = a.duration_seconds != null ? Math.round(a.duration_seconds) : 0;
  const dataT = s != null && idOdkazu && idOdkazu === jVideoId(m) ? ` data-t="${s}"${dBodu ? ` data-d="${dBodu}"` : ''}` : '';
  return `<a class="agenda-video-odkaz" href="${jEscapeHtml(url)}"${dataT} target="_blank" rel="noopener" title="${popis}"><img src="/img/favicons/youtube-com.png" alt="" width="13" height="13" loading="lazy"><span>Video</span>${J_OUTLINK_ICON}</a>`;
}
// začátek bodu v sekundách (shodný se začátkem ve videu): údaj ze zápisu, jinak t= v adrese videa, jinak podle přepisu
function jBodZacatek(a, m){
  if (a.video_ts != null) return Math.floor(a.video_ts);
  const t = a.video_url && /[?&]t=(\d+)/.exec(a.video_url);
  return t ? Number(t[1]) : jPrepisZacatek(m, a);
}
// odkaz „Audio 3:48“ u bodu: klip z mp3 od začátku bodu (data-t, sekundy) po jeho konec (data-d = délka projednávání);
// text je délka klipu. Klik ho nahradí mini přehrávačem (jAudioOtevri), Ctrl/Cmd klik otevře mp3 v nové kartě od #t=
const jCasKratce = s => s >= 3600 ? jCasVidea(s) : `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
function jBodAudioOdkazHtml(a, m){
  // jen u jednání s ověřeným posunem zvuku proti videu (m.audio_offset, sekundy; čas mp3 = čas videa + posun, zjištěno synchronizuj-audio.py)
  const url = jAudioUrl(m), z = url && m.audio_offset != null ? jBodZacatek(a, m) : null;
  if (z == null) return '';
  const s = Math.round(z + m.audio_offset), d = a.duration_seconds != null ? Math.round(a.duration_seconds) : 0;
  if (s < 0) return ''; // bod začíná dřív, než mp3 začíná
  return `<a class="agenda-video-odkaz agenda-audio-odkaz" href="${jEscapeHtml(url)}#t=${s}" data-t="${s}"${d ? ` data-d="${d}"` : ''} target="_blank" rel="noopener" title="Zvukový záznam (mp3) od začátku bodu${d ? ' do jeho konce' : ''}">${J_ZVUK}<span>Audio</span></a>`;
}
// audio = {url, posun, konec} (jen u jednání s ověřeným posunem zvuku, jinak null). Čas u odstavce (data-v = čas ve videu)
// na stránce s vloženým přehrávačem přetočí video (viz jAudioKlik), je-li u bodu otevřený přehrávač audia, ovládá ten (data-t,
// od tohoto místa do konce bodu); jinde vede na YouTube
function jPrepisHtml(useky, videoId, audio){
  return `<p class="agenda-prepis-pozn"><span aria-hidden="true">⚠️</span> Experimentální funkce! – přepis i časování mohou obsahovat chyby.</p>`
    + useky.map(([s, text]) => {
      const sz = audio ? Math.round(s + audio.posun) : 0, dz = audio && audio.konec > sz ? Math.round(audio.konec - sz) : 0;
      const casHtml = audio && sz >= 0 ? `<a class="agenda-prepis-cas agenda-audio-odkaz" href="${jEscapeHtml(audio.url)}#t=${sz}" data-t="${sz}"${dz ? ` data-d="${dz}"` : ''}${videoId ? ` data-v="${s}"` : ''} target="_blank" rel="noopener" title="Přehrát od tohoto místa">${J_ZVUK_PLNY}${videoId ? '<img class="prepis-cas-yt" src="/img/favicons/youtube-com.png" alt="" width="13" height="13" loading="lazy">' : ''}${jCasVidea(s)}</a>`
        : videoId ? `<a class="agenda-prepis-cas" data-v="${s}" href="https://www.youtube.com/watch?v=${videoId}&amp;t=${s}s" target="_blank" rel="noopener" title="Přehrát od tohoto místa na YouTube"><img src="/img/favicons/youtube-com.png" alt="" width="13" height="13" loading="lazy">${jCasVidea(s)}</a>` : `<span class="agenda-prepis-cas">${jCasVidea(s)}</span>`;
      const radky = text.split('>>').map((t, i) => ({t: t.trim(), zmena: i > 0})).filter(x => x.t);
      return `<p>${casHtml} ${radky.map(x => (x.zmena ? '– ' : '') + jEscapeHtml(x.t)).join('<br>')}</p>`;
    }).join('');
}
// plynulé rozbalení/sbalení přepisu: výška (a svislé odsazení) se animuje z/do 0; box při tom nemá posuvník
function jPrepisAnim(box, od, do_, hotovo){
  if (box._anim) box._anim.cancel();
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { if (hotovo) hotovo(); return; }
  const cs = getComputedStyle(box), pt = cs.paddingTop, pb = cs.paddingBottom;
  const stav = h => ({height: h + 'px', paddingTop: h ? pt : '0px', paddingBottom: h ? pb : '0px', opacity: h ? 1 : 0});
  box.style.overflow = 'hidden';
  const a = box._anim = box.animate([stav(od), stav(do_)], {duration: 260, easing: 'ease', fill: 'forwards'});   // fill: po skončení drží koncový stav, než se přepis skryje
  const konec = () => { if (box._anim === a) box._anim = null; if (hotovo) hotovo(); a.cancel(); box.style.overflow = ''; };
  a.onfinish = konec;
  a.oncancel = () => { box.style.overflow = ''; };
}
async function jPrepniPrepis(tl){
  const li = tl.closest('.agenda-item, .u-card'), box = li.querySelector('.agenda-prepis');
  const ukaz = box.hidden || !!box.dataset.zavira;
  tl.setAttribute('aria-expanded', ukaz);
  if (!ukaz) {   // sbalení: nejdřív se přepis zmenší, až potom se skryje
    box.dataset.zavira = '1';
    jPrepisAnim(box, box.offsetHeight, 0, () => { delete box.dataset.zavira; box.hidden = true; });
    return;
  }
  delete box.dataset.zavira;
  box.hidden = false;
  const h1 = box.offsetHeight;
  jPrepisAnim(box, 0, h1);
  if (box.dataset.nacteno) return;
  box.innerHTML = '<p class="agenda-prepis-pozn">Přepis se načítá…</p>';
  const {m, a: bod} = jMmKontext(li), id = jSlugForMeeting(m);
  try {
    J_PREPIS_SOUBORY[id] = J_PREPIS_SOUBORY[id] || fetch(`/jednani/prepisy/body/${id}.json`).then(r => {
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return r.json();
    });
    const data = await J_PREPIS_SOUBORY[id];
      const audioUrl = jAudioUrl(m);
    const zacatek = audioUrl && m.audio_offset != null && bod ? jBodZacatek(bod, m) : null;
    const audio = zacatek == null ? null : {url: audioUrl, posun: m.audio_offset, konec: bod.duration_seconds != null ? zacatek + m.audio_offset + Math.round(bod.duration_seconds) : 0};
    box.innerHTML = jPrepisHtml(data.body[String(bod.n)], jVideoId(m), audio);
    box.dataset.nacteno = '1';
    const zacVidea = bod ? jBodZacatek(bod, m) : null;
    if (zacVidea != null && bod.duration_seconds != null) box.dataset.vkonec = zacVidea + Math.round(bod.duration_seconds);   // konec bodu ve videu: za ním se odstavec nezvýrazňuje
    if (!box.hidden && !box.dataset.zavira) {
      const nyni = box.offsetHeight;   // výška při právě běžící animaci (bez ní: skutečná)
      if (box._anim) box._anim.cancel();
      jPrepisAnim(box, Math.min(nyni, box.offsetHeight), box.offsetHeight);
    }
  } catch (e) {
    delete J_PREPIS_SOUBORY[id];
    box.innerHTML = '<p class="agenda-prepis-pozn">Přepis se nepodařilo načíst. Zkuste to znovu.</p>';
  }
}

// blok multimedia: odkazy Video a Audio a tlačítko Text (přepis se rozbaluje v samostatném .agenda-prepis pod ním)
function jMultimediaHtml(a, m, prepis, video){
  const videoOdkaz = video ? jBodVideoOdkazHtml(a, m) : '';
  const odkaz = prepis ? `<button type="button" class="agenda-prepis-tl" aria-expanded="false">${J_TEXT_IKONA}<span class="agenda-prepis-popis">Text</span><span class="agenda-prepis-sipka" aria-hidden="true"><svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg></span><span class="agenda-prepis-x" aria-hidden="true">${J_AUDIO_IKONY.close}</span></button>` : '';
  const audioOdkaz = jBodAudioOdkazHtml(a, m);
  return audioOdkaz || videoOdkaz || odkaz ? `<div class="multimedia" hidden>${videoOdkaz}${audioOdkaz}${odkaz}</div>` : '';
}
// Mini přehrávač mp3 (karta jednání i rozbalený bod): černý zaoblený blok nahradí odkaz „Audio“ na stejném místě a ve stejné
// velikosti. Play / animovaná vlna (hraje; klik pozastaví), délka klipu a zavření; průběh se plní šedým pozadím bloku, klik do
// bloku přeskočí. Klip bodu hraje od data-t po data-t + data-d, odkaz na karte jednání celé mp3. Hraje vždy jen jeden;
// Ctrl/Cmd/prostřední klik nechá odkaz prohlížeči (otevře mp3 v nové kartě).
const J_AUDIO_IKONY = {
  play: '<svg viewBox="0 0 24 24" width="12" height="12" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>',
  vlna: '<span class="audio-vlna" aria-hidden="true"><i></i><i></i><i></i><i></i></span>',
  close: '<svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>',
  zelva: '<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor" aria-hidden="true"><path d="M3 16a9 8 0 0 1 18 0z"/><circle cx="21.5" cy="12.5" r="2"/><rect x="6" y="16" width="3" height="3" rx="1"/><rect x="15" y="16" width="3" height="3" rx="1"/></svg>',
  kralik: '<svg viewBox="0 0 24 24" width="16" height="16" fill="currentColor" aria-hidden="true"><ellipse cx="10" cy="15" rx="7" ry="4.5"/><circle cx="18.5" cy="11.5" r="3"/><ellipse cx="17" cy="5" rx="1.3" ry="3.5"/><ellipse cx="20.7" cy="5.5" rx="1.3" ry="3.5"/><circle cx="2.8" cy="14" r="1.6"/></svg>'
};
const jRychlostDalsi = r => r === 1 ? 1.5 : r === 1.5 ? 2 : 1;   // 1× → 1,5× → 2× → 1×
let jRychlost = 1;   // rychlost přehrávání karty jednání (1× / 1,5× / 2×), platí i pro další otevření přehrávače
function jAudioZavri(hned){   // hned = bez animace (karta se právě sbalila)
  jAudioBodZavri();   // zavírá-li se velký přehrávač, pilulka u bodu se vrátí na tlačítko Audio
  if (!jAudio) return;
  jAudio.el.pause();
  jAudio.el.removeAttribute('src');
  jAudio.el.load();
  const {box, odkaz} = jAudio;
  jAudio = null;
  if (!hned && box.classList.contains('audio-mini--cta') && box.isConnected && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    // karta jednání: přehrávač se plynule smrskne na velikost tlačítka a pak ho vystřídá
    box.classList.add('audio-mini--zavira');
    box.style.width = odkaz.offsetWidth + 'px';
    const hotovo = () => { box.remove(); odkaz.style.display = ''; };
    let h = false;
    const jednou = () => { if (!h) { h = true; hotovo(); } };
    box.addEventListener('transitionend', e => { if (e.target === box && e.propertyName === 'width') jednou(); });
    setTimeout(jednou, 450);
    return;
  }
  box.remove();
  odkaz.style.display = '';   // jen u karty jednání odkaz přehrávač nahrazuje; v bloku multimedia zůstává vždy vidět
}
// Velký přehrávač audia (tlačítko Audio u celého jednání, pod videem) se při práci s body nesbaluje: tlačítko Audio u bodu ho
// jen ovládá (otevře ho, přetočí na začátek bodu a rozehraje) a místo sebe ukáže pilulku, která zrcadlí jeho stav.
let jAudioBod = null;   // {odkaz, box, start, konec}: pilulka u bodu, která právě nahrazuje tlačítko Audio
function jAudioBodZavri(){
  if (!jAudioBod) return;
  const {box, odkaz} = jAudioBod;
  jAudioBod = null;
  box.remove();
  odkaz.style.display = '';
}
function jAudioBodPilulka(odkaz){
  if (jAudioBod && jAudioBod.odkaz === odkaz) return;
  jAudioBodZavri();
  const el = jAudio.el, start = Number(odkaz.dataset.t || 0), d = Number(odkaz.dataset.d || 0);
  const box = document.createElement('span');
  box.className = 'audio-mini audio-mini--bod audio-mini--dalkove';
  box.setAttribute('role', 'button');
  box.tabIndex = 0;
  box.innerHTML = `<span class="audio-mini-tl">${J_AUDIO_IKONY.vlna}</span><span class="audio-mini-popis">Audio</span><button type="button" class="audio-mini-rychlost" aria-label="Rychlost přehrávání"></button>`;
  odkaz.after(box);
  odkaz.style.display = 'none';
  jAudioBod = {odkaz, box, start, konec: d ? start + d : 0};
  const mine = () => jAudioBod && jAudioBod.box === box && jAudio && jAudio.el === el;
  const obnov = () => {
    if (!mine()) return;
    if (!box.isConnected || !box.offsetParent) { jAudioBodZavri(); return; }   // bod se sbalil nebo překreslil
    box.classList.toggle('audio-mini--pauza', el.paused);
    box.setAttribute('aria-label', el.paused ? 'Audio – přehrát' : 'Audio – pozastavit');
    const k = jAudioBod.konec;
    box.style.setProperty('--audio-p', (k > start ? Math.max(0, Math.min(100, 100 * (el.currentTime - start) / (k - start))) : 0).toFixed(1) + '%');
  };
  ['play', 'pause', 'timeupdate'].forEach(ev => el.addEventListener(ev, obnov));
  const prepni = () => { if (!mine()) return; if (el.paused) el.play().catch(() => {}); else el.pause(); };
  box.addEventListener('click', e => { e.stopPropagation(); if (!e.target.closest('.audio-mini-rychlost')) prepni(); });
  box.addEventListener('keydown', e => { if (e.target === box && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); prepni(); } });
  box.querySelector('.audio-mini-rychlost').addEventListener('click', e => { e.stopPropagation(); jRychlost = jRychlostDalsi(jRychlost); jRychlostObnov(); });
  jRychlostObnov();
  obnov();
}
// velký přehrávač (odkaz Audio u jednání) pro odkaz Audio u bodu; null = není (usnesení, jednání bez celého zvukového záznamu)
function jAudioVelky(odkaz){
  if (odkaz.classList.contains('meeting-cta') || !odkaz.closest('.multimedia')) return null;
  return (odkaz.closest('.meeting-row') || document).querySelector('a.meeting-audio');
}
function jAudioBodVelky(odkaz, velky, skokNa){
  const cil = skokNa != null ? skokNa : Number(odkaz.dataset.t || 0);
  jVideoPauza();
  jVideoPilulkaZavri();
  if (jAudio && jAudio.odkaz === velky) { jAudio.skoc(cil); jAudio.el.play().catch(() => {}); }
  else jAudioOtevri(velky, cil);
  if (jAudio && jAudio.odkaz === velky) jAudioBodPilulka(odkaz);
}
// skokNa = čas v mp3 (s), od kterého se má hrát (časová značka v přepisu); jinak od začátku klipu
function jAudioOtevri(odkaz, skokNa){
  const velky = jAudioVelky(odkaz);
  if (velky) { jAudioBodVelky(odkaz, velky, skokNa); return; }
  jVideoPauza();   // zvuk a vložené video nehrají zároveň: video se pozastaví a jeho pilulka se vrátí na tlačítko Video
  jVideoPilulkaZavri();
  const url = new URL(odkaz.href);
  const start = Number(odkaz.dataset.t || 0), delka = Number(odkaz.dataset.d || 0), konecPevny = delka ? start + delka : 0;
  const zdroj = url.origin + url.pathname;
  if (jAudio && jAudio.odkaz === odkaz) { jAudio.skoc(skokNa != null ? skokNa : jAudio.start); jAudio.el.play().catch(() => {}); return; }
  jAudioZavri();
  const vMm = !!odkaz.closest('.multimedia');
  const w = odkaz.offsetWidth, h = odkaz.offsetHeight, vKarte = odkaz.classList.contains('meeting-cta');
  const box = document.createElement('span');
  box.className = 'audio-mini' + (vKarte ? ' audio-mini--cta' : '');
  if (vKarte) box.style.height = h + 'px';
  if (vKarte) {
    // karta jednání: ▶ celkový čas · posuvník · zbývající čas · ✕
    box.innerHTML = `<button type="button" class="audio-mini-tl" aria-label="Přehrát">${J_AUDIO_IKONY.play}</button>`
      + `<span class="audio-mini-celkem">${delka ? jCasKratce(delka) : '…'}</span>`
      + `<span class="audio-mini-cas" role="slider" tabindex="0" aria-label="Pozice v záznamu" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"><i class="audio-mini-draha"></i></span>`
      + `<span class="audio-mini-zbyva">${delka ? '−' + jCasKratce(delka) : '…'}</span>`
      + `<button type="button" class="audio-mini-rychlost" aria-label="Rychlost přehrávání"></button>`
      + `<button type="button" class="audio-mini-zavrit" aria-label="Zavřít přehrávač" title="Zavřít přehrávač">${J_AUDIO_IKONY.close}</button>`;
  } else {
    // detail bodu: jen vlna a text Audio; klik na celý přehrávač střídá pauzu a přehrávání
    box.classList.add('audio-mini--bod');
    box.setAttribute('role', 'button');
    box.tabIndex = 0;
    box.setAttribute('aria-label', 'Audio – pozastavit');
    box.innerHTML = `<span class="audio-mini-tl">${J_AUDIO_IKONY.vlna}</span><span class="audio-mini-popis">Audio</span><button type="button" class="audio-mini-rychlost" aria-label="Rychlost přehrávání"></button>`;
  }
  odkaz.after(box);
  odkaz.style.display = 'none';
  if (vKarte) {   // rozbalení: z velikosti tlačítka na celou šířku (min. 200 px)
    box.style.width = w + 'px';
    box.getBoundingClientRect();
    box.classList.add('audio-mini--siroky');
    box.style.width = 'calc(100% - var(--audio-okraj, 0px))';
  }
  const el = new Audio();
  jAudio = {el, box, odkaz, start};
  const tl = box.querySelector('.audio-mini-tl'), cas = box.querySelector('.audio-mini-cas') || document.createElement('span');
  const rychl = box.querySelector('.audio-mini-rychlost');
  const rychlIkona = () => { if (rychl) { const t = String(jRychlost).replace('.', ',') + '×'; rychl.innerHTML = `<span class="audio-mini-rychlost-kolo" aria-hidden="true">${String(jRychlost).replace('.', ',')}x</span>`; rychl.title = `Rychlost ${t} (klik: ${String(jRychlostDalsi(jRychlost)).replace('.', ',')}×)`; rychl.setAttribute('aria-label', `Rychlost přehrávání ${t}`); el.defaultPlaybackRate = el.playbackRate = jRychlost; } };
  const konec = () => konecPevny || (isFinite(el.duration) ? el.duration : 0);   // konec klipu v mp3 (s)
  const aktivni = () => jAudio && jAudio.el === el;   // starý přehrávač po zavření ještě chvíli hlásí události
  const ikona = () => {
    if (!aktivni()) return;
    if (box.classList.contains('audio-mini--bod')) {   // detail bodu: vlna stojí, když je pauza
      box.classList.toggle('audio-mini--pauza', el.paused);
      box.setAttribute('aria-label', el.paused ? 'Audio – přehrát' : 'Audio – pozastavit');
      return;
    }
    tl.innerHTML = el.paused ? J_AUDIO_IKONY.play : J_AUDIO_IKONY.vlna;
    tl.setAttribute('aria-label', el.paused ? 'Přehrát' : 'Pozastavit');
  };
  const zobraz = () => {
    const k = konec();
    if (!delka && k && !vKarte) cas.textContent = jCasKratce(Math.round(k - start));
    const p = k > start ? Math.max(0, Math.min(100, 100 * (el.currentTime - start) / (k - start))) : 0;
    box.style.setProperty('--audio-p', p.toFixed(1) + '%');
    if (vKarte && k > start) {
      const celkem = box.querySelector('.audio-mini-celkem'), zbyva = box.querySelector('.audio-mini-zbyva');
      if (celkem) celkem.textContent = jCasKratce(Math.round(k - start));
      if (zbyva) zbyva.textContent = '−' + jCasKratce(Math.max(0, Math.round(k - Math.max(start, el.currentTime))));
    }
    cas.setAttribute('aria-valuenow', Math.round(p));
  };
  const skoc = s => { const k = konec(); if (k) { el.currentTime = Math.max(start, Math.min(k, s)); zobraz(); } else { el.currentTime = s; } };
  jAudio.skoc = skoc;
  // přepis bodu: odstavec s právě hraným časem se zvýrazní a posune na začátek černého bloku
  const li = odkaz.closest('.agenda-item, .u-card'), pr = li && li.querySelector('.agenda-prepis');
  const sleduj = () => {
    if (pr) { if (!pr.hidden) jPrepisZvyrazni(pr, el.currentTime, 'data-t', 0); return; }
    // velký přehrávač (celé jednání): zvýrazňuje se v každém otevřeném přepisu, jen uvnitř bodu (konec = začátek + délka bodu)
    document.querySelectorAll('.agenda-prepis:not([hidden])').forEach(p => {
      const lk = p.closest('.agenda-item, .u-card').querySelector('.multimedia a.agenda-audio-odkaz');
      jPrepisZvyrazni(p, el.currentTime, 'data-t', lk && lk.dataset.d ? Number(lk.dataset.t) + Number(lk.dataset.d) : 0);
    });
  };
  const naZacatek = () => { el.pause(); el.currentTime = start; zobraz(); };   // konec klipu: zpět na začátek, další play hraje znovu
  box.addEventListener('click', e => {
    e.stopPropagation();   // klik do přehrávače nerozbaluje ani nesbaluje kartu
    if (vKarte || vMm || e.target.closest('button')) return;
    const r = box.getBoundingClientRect(), k = konec();
    if (k) skoc(start + (k - start) * (e.clientX - r.left) / r.width);
  });
  if (vKarte) {   // posuvník: klik i tažení (myš, dotyk, pero)
    const lista = cas;
    const naPozici = e => {
      const r = lista.getBoundingClientRect(), k = konec();
      if (k > start && r.width) skoc(start + (k - start) * Math.max(0, Math.min(1, (e.clientX - r.left) / r.width)));
    };
    let tahne = false;
    lista.addEventListener('pointerdown', e => {
      if (e.button !== 0) return;
      tahne = true;
      box.classList.add('audio-mini--tahne');
      lista.setPointerCapture(e.pointerId);
      naPozici(e);
      e.preventDefault();
    });
    lista.addEventListener('pointermove', e => { if (tahne) naPozici(e); });
    const konecTahu = e => { if (!tahne) return; tahne = false; box.classList.remove('audio-mini--tahne'); if (lista.hasPointerCapture(e.pointerId)) lista.releasePointerCapture(e.pointerId); };
    lista.addEventListener('pointerup', konecTahu);
    lista.addEventListener('pointercancel', konecTahu);
  }
  const prepni = () => { if (el.paused) el.play().catch(() => {}); else el.pause(); };
  if (vMm) {
    // malý přehrávač: tažení (myš, dotyk, pero) posouvá průběh (šedé pozadí = pozice); prosté kliknutí střídá pauzu a přehrávání
    let tazeni = null, bylTah = false;
    const naPoziciMm = e => {
      const r = box.getBoundingClientRect(), k = konec();
      if (k > start && r.width) skoc(start + (k - start) * Math.max(0, Math.min(1, (e.clientX - r.left) / r.width)));
    };
    box.addEventListener('pointerdown', e => {
      if (e.button !== 0 || e.target.closest('button')) return;
      tazeni = {x: e.clientX, tahne: false};
      bylTah = false;
    });
    box.addEventListener('pointermove', e => {
      if (!tazeni) return;
      if (!tazeni.tahne) {
        if (Math.abs(e.clientX - tazeni.x) < 4) return;
        tazeni.tahne = true;
        box.classList.add('audio-mini--tahne');
        box.setPointerCapture(e.pointerId);
      }
      naPoziciMm(e);
    });
    const konecTahuMm = e => {
      if (!tazeni) return;
      bylTah = tazeni.tahne;
      tazeni = null;
      box.classList.remove('audio-mini--tahne');
      if (box.hasPointerCapture(e.pointerId)) box.releasePointerCapture(e.pointerId);
    };
    box.addEventListener('pointerup', konecTahuMm);
    box.addEventListener('pointercancel', konecTahuMm);
    box.addEventListener('click', e => {
      if (bylTah) { bylTah = false; return; }   // po tažení klik pauzu nepřepíná
      prepni();
    });
    box.addEventListener('keydown', e => { if (e.target === box && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); prepni(); } });
  } else {
    tl.addEventListener('click', prepni);
  }
  const zavrit = box.querySelector('.audio-mini-zavrit');
  if (zavrit) zavrit.addEventListener('click', e => { e.stopPropagation(); jAudioZavri(); });   // přehrávač se skryje, vrátí se tlačítko Audio
  if (rychl) rychl.addEventListener('click', e => { e.stopPropagation(); jRychlost = jRychlostDalsi(jRychlost); rychlIkona(); jRychlostObnov(); });
  rychlIkona();
  cas.addEventListener('keydown', e => {
    const krok = {ArrowLeft: -10, ArrowRight: 10}[e.key];
    if (krok == null) return;
    e.preventDefault();
    skoc(el.currentTime + krok);
  });
  el.addEventListener('play', ikona);
  el.addEventListener('play', () => { jVideoPauza(); jVideoPilulkaZavri(); });   // zvuk a vložené video nehrají zároveň
  el.addEventListener('pause', ikona);
  el.addEventListener('loadedmetadata', () => { if (aktivni()) zobraz(); });
  el.addEventListener('ended', () => { if (aktivni()) naZacatek(); });
  el.addEventListener('timeupdate', () => {
    if (!aktivni()) return;
    if (!box.isConnected || !box.offsetParent) { jAudioZavri(); return; }   // karta se sbalila nebo překreslila
    if (konecPevny && el.currentTime >= konecPevny) { naZacatek(); return; }
    zobraz();
    sleduj();
  });
  el.addEventListener('error', () => {   // např. soubor se z cizí domény nenačte: nabídnout otevření mp3 zvlášť
    if (!aktivni()) return;
    box.classList.add('audio-mini--chyba');
    if (vMm) { box.innerHTML = `<a class="audio-mini-chyba" href="${jEscapeHtml(zdroj)}${start ? '#t=' + start : ''}" target="_blank" rel="noopener">Otevřít mp3</a>`; return; }
    cas.outerHTML = `<a class="audio-mini-chyba" href="${jEscapeHtml(zdroj)}${start ? '#t=' + start : ''}" target="_blank" rel="noopener">Otevřít mp3</a>`;
    tl.disabled = true;
    if (rychl) rychl.disabled = true;
  });
  el.src = zdroj + '#t=' + (skokNa != null ? skokNa : start);
  el.play().catch(() => {});
}

// ===== Vložené video jednání (stránka jednání: .jd-video iframe) =====
// Tlačítko „Video“ u bodu i časové značky v přepisu přetáčejí vložený přehrávač YouTube, přehrávání videa zvýrazňuje a posouvá
// přepis. Přehrávač se ovládá zprávami (enablejsapi=1), bez načítání skriptu z YouTube; zprávy s časem posílá po přihlášení
// k odběru (event „listening“). Než je připravený, přetočí se přes start=. Zvuk (mp3) a video nehrají zároveň.
const J_YT_ORIGIN = 'https://www.youtube-nocookie.com';
const jYtPosli = (f, func, args) => f.contentWindow.postMessage(JSON.stringify({event: 'command', func, args: args || []}), J_YT_ORIGIN);
const jVideoEmbed = od => ((od && od.closest('.meeting-row')) || document).querySelector('.jd-video iframe') || document.querySelector('.jd-video iframe');
function jVideoPauza(){
  const f = document.querySelector('.jd-video iframe');
  if (f && f.dataset.pripraven) jYtPosli(f, 'pauseVideo');
}
// rychlost přehrávání je společná pro zvuk i video: obnoví všechna kolečka s rychlostí a nastaví ji zvuku i videu
function jRychlostObnov(){
  const t = String(jRychlost).replace('.', ',');
  document.querySelectorAll('.audio-mini-rychlost').forEach(b => {
    b.innerHTML = `<span class="audio-mini-rychlost-kolo" aria-hidden="true">${t}x</span>`;
    b.title = `Rychlost ${t}× (klik: ${String(jRychlostDalsi(jRychlost)).replace('.', ',')}×)`;
    b.setAttribute('aria-label', `Rychlost přehrávání ${t}×`);
  });
  if (jAudio) jAudio.el.defaultPlaybackRate = jAudio.el.playbackRate = jRychlost;
  const f = document.querySelector('.jd-video iframe');
  if (f && f.dataset.pripraven && jVideo) jYtPosli(f, 'setPlaybackRate', [jRychlost]);
}
// odstavec přepisu s právě hraným časem (atribut data-t = zvuk, data-v = video) se zvýrazní a přepis se na něj posune;
// konec = konec bodu v téže časové ose (0 = neznámý): za ním se nezvýrazňuje nic
function jPrepisZvyrazni(pr, cas, attr, konec){
  let cil = null;
  pr.querySelectorAll(`a.agenda-prepis-cas[${attr}]`).forEach(a => { if (Number(a.getAttribute(attr)) <= cas + 0.3) cil = a.closest('p'); });
  if (cil && konec && cas > konec) cil = null;
  const hraje = pr.querySelector('p.agenda-prepis-hraje');
  if (cil === hraje) return;
  if (hraje) hraje.classList.remove('agenda-prepis-hraje');
  if (!cil) return;
  cil.classList.add('agenda-prepis-hraje');
  pr.scrollTo({top: cil.offsetTop - pr.offsetTop - 8, behavior: 'smooth'});
}
function jVideoPreved(f, s){
  jAudioZavri();   // zvuk a vložené video nehrají zároveň: zvuk se zastaví a jeho pilulka se vrátí na tlačítko Audio
  if (f.dataset.pripraven) {
    jYtPosli(f, 'seekTo', [s, true]);
    jYtPosli(f, 'playVideo');
    if (jVideo) jYtPosli(f, 'setPlaybackRate', [jRychlost]);
  } else {   // přehrávač se ještě nenačetl (loading="lazy") nebo neodpovídá: načte se rovnou od zadaného času
    const u = new URL(f.src);
    u.searchParams.set('start', s);
    u.searchParams.set('autoplay', '1');
    f.src = u.href;
  }
  // přehrávač mimo obraz (typicky na mobilu, kde je nad programem) se zobrazí
  const r = f.getBoundingClientRect(), nav = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--nav-h')) || 0;
  if (r.top < nav || r.bottom > innerHeight) {
    f.closest('.jd-video').scrollIntoView({behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'center'});
  }
}
document.addEventListener('load', e => {   // load nebublá, ale zachytává se: po načtení přehrávače se přihlásíme k odběru jeho zpráv
  const f = e.target;
  if (!(f instanceof HTMLIFrameElement) || !f.closest('.jd-video')) return;
  delete f.dataset.pripraven; delete f.dataset.stav;
  f.contentWindow.postMessage(JSON.stringify({event: 'listening', id: 1, channel: 'widget'}), J_YT_ORIGIN);
}, true);
window.addEventListener('message', e => {
  if (e.origin !== J_YT_ORIGIN) return;
  const f = [...document.querySelectorAll('.jd-video iframe')].find(x => x.contentWindow === e.source);
  if (!f) return;
  f.dataset.pripraven = '1';
  let d; try { d = JSON.parse(e.data); } catch { return; }
  const i = d && d.info;
  if (!i) return;
  const bylo = f.dataset.stav;
  if (i.playerState != null) {
    f.dataset.stav = i.playerState;
    if (i.playerState === 1 && bylo !== '1' && jAudio) jAudioZavri();   // video se rozehrálo (i přímo v přehrávači): zvuk se zastaví a vrátí se tlačítko Audio
  }
  if (i.playerState === 1 && bylo !== '1' && jVideo && i.playbackRate != null && i.playbackRate !== jRychlost) jYtPosli(f, 'setPlaybackRate', [jRychlost]);   // YouTube po novém načtení začíná na 1×
  jVideoPilulkaObnov(f, i);
  if (i.currentTime != null && !(jAudio && !jAudio.el.paused)) {
    document.querySelectorAll('.agenda-prepis:not([hidden])').forEach(pr => jPrepisZvyrazni(pr, i.currentTime, 'data-v', Number(pr.dataset.vkonec) || 0));
  }
});
// Detail bodu: tlačítko „Video“ se po kliknutí změní na černou pilulku jako u audia (vlna + Video + rychlost; klik střídá
// pozastavení a přehrávání, průběh bodu se plní šedým pozadím). Najednou je otevřená nejvýše jedna.
let jVideo = null;   // {f, box, odkaz, start, konec}: pilulka, která právě nahrazuje tlačítko Video
function jVideoPilulkaZavri(){
  if (!jVideo) return;
  const {box, odkaz} = jVideo;
  jVideo = null;
  box.remove();
  odkaz.style.display = '';
}
function jVideoPrepni(f){
  if (f.dataset.stav === '1' || f.dataset.stav === '3') { jYtPosli(f, 'pauseVideo'); return; }
  jAudioZavri();
  jYtPosli(f, 'setPlaybackRate', [jRychlost]);
  jYtPosli(f, 'playVideo');
}
function jVideoPilulkaObnov(f, i){
  if (!jVideo || jVideo.f !== f) return;
  const {box, start, konec} = jVideo;
  if (!box.isConnected || !box.offsetParent) { jVideoPilulkaZavri(); return; }   // bod se sbalil nebo překreslil
  if (i.playerState != null) {
    const hraje = i.playerState === 1 || i.playerState === 3;
    box.classList.toggle('audio-mini--pauza', !hraje);
    box.setAttribute('aria-label', hraje ? 'Video – pozastavit' : 'Video – přehrát');
  }
  if (i.currentTime != null && konec > start) {
    box.style.setProperty('--audio-p', Math.max(0, Math.min(100, 100 * (i.currentTime - start) / (konec - start))).toFixed(1) + '%');
  }
}
// skokNa = čas ve videu (s), od kterého se má hrát (značka v přepisu); jinak od začátku bodu
function jVideoOtevri(odkaz, f, skokNa){
  const start = Number(odkaz.dataset.t), d = Number(odkaz.dataset.d || 0), cil = skokNa != null ? skokNa : start;
  if (!(jVideo && jVideo.odkaz === odkaz)) {
    jVideoPilulkaZavri();
    const box = document.createElement('span');
    box.className = 'audio-mini audio-mini--bod audio-mini--video';
    box.setAttribute('role', 'button');
    box.tabIndex = 0;
    box.setAttribute('aria-label', 'Video – pozastavit');
    box.innerHTML = `<span class="audio-mini-tl">${J_AUDIO_IKONY.vlna}</span><span class="audio-mini-popis">Video</span><button type="button" class="audio-mini-rychlost" aria-label="Rychlost přehrávání"></button>`;
    odkaz.after(box);
    odkaz.style.display = 'none';
    jVideo = {f, box, odkaz, start, konec: d ? start + d : 0};
    box.addEventListener('click', e => {
      e.stopPropagation();   // klik do přehrávače nerozbaluje ani nesbaluje bod
      if (e.target.closest('.audio-mini-rychlost')) return;
      jVideoPrepni(f);
    });
    box.addEventListener('keydown', e => { if (e.target === box && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); jVideoPrepni(f); } });
    box.querySelector('.audio-mini-rychlost').addEventListener('click', e => { e.stopPropagation(); jRychlost = jRychlostDalsi(jRychlost); jRychlostObnov(); });
    jRychlostObnov();
  }
  jVideoPreved(f, cil);
}
// přetočení videa z časové značky: je-li u bodu tlačítko Video, otevře se (nebo zůstane otevřená) pilulka a značka ji přetočí
function jVideoZeZnacky(znacka, f, s){
  const odkaz = znacka.closest('.agenda-item, .u-card').querySelector('.multimedia a.agenda-video-odkaz:not(.agenda-audio-odkaz)[data-t]');
  if (odkaz) jVideoOtevri(odkaz, f, s); else jVideoPreved(f, s);
}
function jVideoKlik(e){
  const odkaz = e.target.closest('a.agenda-video-odkaz:not(.agenda-audio-odkaz)[data-t], a.agenda-prepis-cas[data-v]:not(.agenda-audio-odkaz)');
  if (!odkaz || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
  const f = jVideoEmbed(odkaz);
  if (!f) return;   // bez vloženého přehrávače zůstává odkaz na YouTube
  e.preventDefault();
  if (odkaz.classList.contains('agenda-prepis-cas')) jVideoZeZnacky(odkaz, f, Number(odkaz.dataset.v));
  else jVideoOtevri(odkaz, f);
}

function jAudioKlik(e){
  const odkaz = e.target.closest('a.meeting-audio, a.agenda-audio-odkaz');
  if (!odkaz || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
  e.preventDefault();
  // časová značka v přepisu ovládá přehrávač v bloku multimedia téhož bodu (od značky), sama ho nenahrazuje
  if (odkaz.classList.contains('agenda-prepis-cas')) {
    const bod = odkaz.closest('.agenda-item, .u-card'), f = jVideoEmbed(odkaz);
    // stránka s vloženým videem: značka přetočí video, pokud u bodu není otevřený přehrávač audia (ten pak ovládá dál)
    if (f && odkaz.dataset.v != null && !(jAudio && (jAudio.odkaz.closest('.agenda-item, .u-card') === bod || jAudio.box.classList.contains('audio-mini--cta')))) { jVideoZeZnacky(odkaz, f, Number(odkaz.dataset.v)); return; }
    const tl = bod.querySelector('.multimedia > a.agenda-audio-odkaz');
    if (tl) jAudioOtevri(tl, Number(odkaz.dataset.t));
    return;
  }
  jAudioOtevri(odkaz);
}
