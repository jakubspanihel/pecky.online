// Detail jednání: vykreslení programu, usnesení a hlasování jednoho jednání a ovládání (body, klávesnice, swipe).
// Sdílí ho stránka jednání (jednani/<id>/index.html) a seznam /jednani/. Generuje se z něj nic; upravuje se tady.
// Čeká v dokumentu kontejner #jednani-results; nic nespouští samo, stránka volá jednaniStranka() / jDetailPripoj().

let JEDNANI_DB = null;
let PARCEL_STARSI = {};   // {id jednání: {číslo: URL}} — jednani/parcely-starsi.json (katastr určený u každé zmínky)
let J_TERMINY = {};       // číslo usnesení -> {z: zodpovídá, t: termín, i: ihned, u: ukončeno}, usneseni/terminy.json
let J_SHRNUTI = {};   // id jednání -> {temata, clanek} (HTML z buildu), jednani/detail-shrnuti.json
let TERM_BOUNDARIES = [];  // hranice volebních období, z jednani/volebni-obdobi.json

function jFormatDateZeroPad(iso){
  if (!iso) return '';
  const parts = iso.split('-');
  if (parts.length !== 3) return iso;
  const [y, mo, d] = parts;
  return `${d}. ${mo}. ${y}`;
}
// výbory zastupitelstva (jednani/vybory.json, zdroj pecky.cz) — na rozdíl od
// Rady/ZM nejsou na usneseni.cz, jednání nečíslují a nemají video
const J_VYBOR_TYPES = ['Finanční výbor', 'Kontrolní výbor'];
// komise rady města a pracovní skupina (jednani/komise.json) — stejný tvar
// záznamu jako u výborů, navíc `group: 'komise'`, `bodies` (orgány, kterých
// se jednání týká — společné jednání kulturní komise a pracovní skupiny má dva)
// a `summary` (věcné shrnutí z textu zápisu); jIsVybor proto platí pro oba
const J_KOMISE_TYPES = ['Sportovní komise', 'Kulturní komise', 'Stavebně-dopravní komise', 'Pracovní skupina pro oslavy 100 let', 'Sbor pro občanské záležitosti', 'Školská rada'];
function jIsKomise(m){ return m.group === 'komise'; }
function jIsVybor(m){ return J_VYBOR_TYPES.includes(m.type) || jIsKomise(m); }
function jMeetingTypeGenitive(type){
  if (type === 'Rada') return 'rady';
  if (type === 'Zastupitelstvo') return 'zastupitelstva';
  if (type === 'Finanční výbor') return 'finančního výboru';
  if (type === 'Kontrolní výbor') return 'kontrolního výboru';
  if (type === 'Sportovní komise') return 'sportovní komise';
  if (type === 'Kulturní komise') return 'kulturní komise';
  if (type === 'Stavebně-dopravní komise') return 'stavebně-dopravní komise';
  if (type === 'Pracovní skupina pro oslavy 100 let') return 'pracovní skupiny pro oslavy 100 let';
  if (type === 'Sbor pro občanské záležitosti') return 'sboru pro občanské záležitosti';
  if (type === 'Školská rada') return 'školské rady';
  return (type || '').toLowerCase();
}
// trvalý odkaz na konkrétní jednání: #rada-2026-08-31, #zastupitelstvo-2026-06-24,
// #financni-vybor-2025-11-11, #kontrolni-vybor-2023-05-24
function jFormatAttendance(m){
  const a = m.attendance;
  if (!a || a.present == null || a.total == null) return '';
  if (m.type === 'Rada') return `sešlo se ${a.present} ze ${a.total} radních`;
  if (m.type === 'Zastupitelstvo') return `sešlo se ${a.present} z ${a.total} zastupitelů`;
  if (jIsKomise(m)) return `sešlo se ${a.present} z ${a.total} členů`;
  if (jIsVybor(m)) return `sešlo se ${a.present} ze ${a.total} členů výboru`;
  return `sešlo se ${a.present} z ${a.total}`;
}
function jFormatDuration(sec){
  const totalMin = Math.round(sec / 60);
  const h = Math.floor(totalMin / 60), m = totalMin % 60;
  return h > 0 ? `${h}\u00a0h\u00a0:\u00a0${String(m).padStart(2, '0')}\u00a0min` : `${m}\u00a0min`;
}
function jFormatDate(iso){
  if (!iso) return '';
  const parts = iso.split('-');
  if (parts.length !== 3) return iso;
  const [y, mo, d] = parts;
  return `${parseInt(d, 10)}. ${parseInt(mo, 10)}. ${y}`;
}

// Starší jednání (úřední deska, archiv města, noviny): odkazy po jednáních z parcely-starsi.json, ne z ploché
// mapy — číslo parcely platí jen v rámci katastru a v jednom zápisu jich je víc. Zmínka bez záznamu zůstane textem.
function jLinkParcelyStarsi(escapedHtml, meetingId){
  const map = PARCEL_STARSI[meetingId];
  if (!escapedHtml || !map) return escapedHtml;
  const odkaz = num => map[num] ? `<a href="${map[num]}" target="_blank" rel="noopener" title="Detail parcely ${num} na Nahlížení do KN (VDP) ↗">${num}</a>` : num;
  // i další čísla výčtu, stejné pravidlo jako J_PARC_RE (helpers.js), navíc s „parc. č.“
  return escapedHtml.replace(/(parc\.?\s*(?:č\.?\s*)?)(\d{1,5}(?:\/\d{1,3})?)((?:\s*(?:,|a(?!\p{L}))\s*(?:č\.\s*)?\d{1,5}\/\d{1,3}(?![\d\/])(?!\s*(?:ideál|id\.|podíl|spoluvlast|z\s+celku)))*)/giu,
    (whole, pred, prvni, dalsi) => pred + odkaz(prvni) + dalsi.replace(/\d{1,5}\/\d{1,3}/g, odkaz));
}
function jLinkedText(text, meetingId){
  return meetingId ? jLinkRefs(jLinkParcelyStarsi(jEscapeHtml(text || ''), meetingId))
                   : jLinkParcely(jEscapeHtml(text || ''));
}
function jHighlightLinked(text, rawQuery, meetingId){
  return hZvyrazni(jLinkedText(text, meetingId), hSlova(rawQuery, 2));
}

// Doplní jednání o program, usnesení a odvozená pole (dřív se to dělalo pro celý archiv při načtení stránky):
// normalizovaný text pro hledání, výsledek usnesení, párování usnesení s body programu, revokace.
// Revokace počítá build (`zruseno` v data.json), protože revokující usnesení bývá v jiném jednání.
function jPripravJednani(m, zruseno, vyborOdkazy){
  m.agenda = m.agenda || [];
  m.resolutions = m.resolutions || [];
  // počty do souhrnu pod tématy (jPocetUsneseni); v seznamu je mají záznamy hotové
  m.n_usneseni = m.resolutions.length;
  m.n_prijato = m.resolutions.filter(r => r.adopted).length;
  m.n_bez_vysledku = m.resolutions.filter(r => r.adopted == null).length;
  if (m._starsi) {   // starší jednání mají jen text dokumentu, bez bodů programu a usnesení po jednom
    m._textNorm = jNorm((m.doc_title || '') + ' ' + (m.text || ''));
    return;
  }
  m.resolutions.forEach(r => {
    r._norm = jNorm([r.n, r.item, r.text].filter(Boolean).join(' '));
    r._outcome = jClassifyOutcome(r.text);
    const z = r.n && zruseno[r.n.toUpperCase()];
    if (z) r._revokedBy = z;
  });
  m.agenda.forEach(a => { a._norm = jNorm(a.t); a._res = []; });
  if (jIsVybor(m)) {
    // usnesení výborů většinou nemají číslo ani vlastní „item“ — vypisují
    // se samostatným blokem pod programem, ne párováním k bodům; štítek
    // bere výsledek hlasování ze zápisu (adopted), ne jen sloveso
    // adopted: null = zápis hlasování neuvádí → štítek jen podle slovesa
    m.resolutions.forEach(r => {
      if (r.adopted === false) r._outcome = {label: 'Neschváleno', cls: 'zamitnuto'};
      else if (!r._outcome && r.adopted === true) r._outcome = {label: 'Přijato', cls: 'hotovo'};
    });
    m._unmatchedRes = [];
    return;
  }
  // spárovat usnesení s body programu, ze kterých vzešla (fuzzy shoda textu)
  const unmatched = [];
  m.resolutions.forEach(r => {
    // přesná shoda textu je nejčastější a levná — fuzzy porovnání jen když chybí
    const item = jTextClean(r.item);
    const exact = item && m.agenda.find(a => jTextClean(a.t) === item);
    if (exact) { exact._res.push(r); return; }
    let best = null, bestScore = 0;
    m.agenda.forEach(a => {
      const score = jTextSim(a.t, r.item);
      if (score > bestScore) { bestScore = score; best = a; }
    });
    if (best && bestScore >= 0.5) best._res.push(r);
    else unmatched.push(r);
  });
  m._unmatchedRes = unmatched;
  // body o zápisu z jednání výboru odkazují na jednání výboru (vazby počítá build: `vybor_odkazy` v data.json)
  m.agenda.forEach(a => {
    const v = (vyborOdkazy || {})[String(a.n)];
    if (v) a._vyborLinks = v;
  });
}

// rada a zastupitelstvo bez zápisu: avatary podle funkcí platných k datu jednání
// (stejně jako karty na Domů, _rada_avatary v build.py); nejde o docházku
let J_PEOPLE = new Map(), J_AFF = [];
function jRoleAvatarsHtml(m, banner){
  if (m.type !== 'Rada' && m.type !== 'Zastupitelstvo') return '';
  const poradi = {starosta: 0, mistostarosta: 1, rada: 2};
  if (m.type === 'Zastupitelstvo') poradi.zastupitel = 2;
  const role = new Map();
  J_AFF.forEach(a => {
    if (!a.from && !a.to && !a.current) return;
    if (a.organization_id !== 'mesto-pecky' || !(a.role_type in poradi)) return;
    if ((a.from && a.from > m.date) || (a.to && m.date > a.to)) return;
    role.set(a.person_id, Math.min(role.has(a.person_id) ? role.get(a.person_id) : 9, poradi[a.role_type]));
  });
  return [...role.keys()].map(id => J_PEOPLE.get(id)).filter(Boolean)
    .sort((a, b) => role.get(a.id) - role.get(b.id) || a.last_name.localeCompare(b.last_name, 'cs') || a.first_name.localeCompare(b.first_name, 'cs'))
    .map(p => { const n = `${p.first_name} ${p.last_name}`; return (banner ? jBannerAvatarHtml : jAvatarHtml)(n, '', n, true); }).join('');
}

// adresa stránky jednání podle nového id (RRRR-MM-DD-typ)
const jUrlJednani = id => `/jednani/${id}/`;
// hash bodu programu na stránce jednání; bez bodu zůstane jen adresa (bez hashe)
const jHashBodu = bod => bod == null ? location.pathname + location.search : '#bod-' + encodeURIComponent(bod);
// jednání, která mají jen text dokumentu (úřední deska, archiv města, noviny)
const J_ZDROJE_STARSI = ['starsi-jednani', 'noviny-jednani'];

function jResInfoIcon(r){
  if (!r.text) return '';
  return `<button type="button" class="info-icon" title="${jEscapeHtml(r.text)}" aria-label="Zobrazit text usnesení">i</button>`;
}
function jResInfoText(r){
  if (!r.text) return '';
  return `<div class="info-toggle-text" hidden>${jEscapeHtml(r.text)}</div>`;
}

// text usnesení v rozbaleném bodu: nadpis (číslo usnesení, odkaz na usneseni.cz), pak text; stav ukazuje
// kroužek u bodu
// bez detail-stránky usnesení (nejnovější jednání ji v datech ještě nemají) odkazuje
// na seznam usnesení celého jednání na usneseni.cz
// vnitřek rozbaleného usnesení: text, Zodpovídá a Termín, blok hlasování se zdrojem a ikonou sdílení
// (vzhled společný se stránkou Usnesení, assets/helpers.js)
function jResDetailHtml(r, m){
  const href = r.url || (m && m.links && m.links.resolutions) || '';
  const kratce = jPoctyHlasuKratce(r, r.vote_names);
  const stav = jOutcomeBadgeHtml(r) + (kratce ? `<span class="res-stav-hlasy">${kratce}</span>` : '');   // štítek výsledku a hlasování jsou v šedém bloku s textem
  return jVotesBlockHtml(r, r.vote_names, '', {telo: jResBodyHtml(r.text, '', stav), termin: jTerminHtml(J_TERMINY[(r.n || '').toUpperCase()]), url: href, label: jResLabel(r.n), share: r.n ? '/usneseni/insta.html#' + r.n : ''});
}
function jRenderResItem(r, m){
  if (!r.text) return '';
  // pod bodem je vidět jen šedý blok s textem; klik na něj zobrazí/skryje hlasování, termín a zdroj (jResToggle)
  return `<div class="agenda-res agenda-res--toggle"><div class="info-toggle-text" hidden>${jResDetailHtml(r, m).replace('<div class="res-telo">', '<div class="res-telo" tabindex="0" aria-expanded="false" title="Klikněte pro hlasování a další informace">')}</div></div>`;
}
// usnesení bez bodu programu (jednání bez programu, nepřiřazená usnesení): název bodu a pod ním stejný,
// vždy rozbalený blok jako u usnesení pod bodem programu
function jRenderResBlock(r, m){
  return `<div class="res-orphan"><div class="res-orphan-item">${jLinkedText(r.item || jResLabel(r.n))}</div><div class="agenda-res"><div class="info-toggle-text">${jResDetailHtml(r, m)}</div></div></div>`;
}

// Návrh usnesení, který neprošel hlasováním — na rozdíl od m.resolutions
// (jen přijatá usnesení, jak je vede usneseni.cz) nemá číslo ani odkaz,
// jen text návrhu a výsledek hlasování. Viz jednani/README.md → "Zamítnuté návrhy usnesení".
function jRenderRejectedVote(rv){
  // stejná stavba jako u přijatého usnesení (jRenderResItem): štítek a zkrácené hlasování jsou v šedém bloku
  // s textem, klik na něj zobrazí/skryje hlasování
  const kratce = jPoctyHlasuKratce(rv, null);
  const stav = '<span class="tag res-outcome zamitnuto">Nepřijato</span>' + (kratce ? `<span class="res-stav-hlasy">${kratce}</span>` : '');
  const telo = jResBodyHtml(rv.text, '', stav).replace('<div class="res-telo">', '<div class="res-telo" tabindex="0" aria-expanded="false" title="Klikněte pro hlasování">');
  return `<div class="agenda-res agenda-res--toggle"><div class="info-toggle-text" hidden>${jVotesBlockHtml(rv, null, '', {telo})}</div></div>`;
}


function jIsFutureMeeting(dateIso){
  const now = new Date();
  const today = now.getFullYear() + '-' + String(now.getMonth() + 1).padStart(2, '0') + '-' + String(now.getDate()).padStart(2, '0');
  return (dateIso || '') > today;
}
function jIsTodayMeeting(dateIso){
  const now = new Date();
  const today = now.getFullYear() + '-' + String(now.getMonth() + 1).padStart(2, '0') + '-' + String(now.getDate()).padStart(2, '0');
  return (dateIso || '') === today;
}
// chip u budoucího jednání: zítra / pozítří / název dne (méně než 7 dní) / za N dní
function jUntilChipHtml(dateIso){
  if (!jIsFutureMeeting(dateIso)) return '';
  const now = new Date();
  const [y, mo, d] = dateIso.split('-').map(Number);
  const days = Math.round((Date.UTC(y, mo - 1, d) - Date.UTC(now.getFullYear(), now.getMonth(), now.getDate())) / 86400000);
  const DEN = ['V neděli', 'V pondělí', 'V úterý', 'Ve středu', 'Ve čtvrtek', 'V pátek', 'V sobotu'];
  const txt = days === 1 ? 'Zítra'
    : days === 2 ? 'Pozítří'
    : days < 7 ? DEN[new Date(Date.UTC(y, mo - 1, d)).getUTCDay()]
    : `za ${days} ${days < 5 ? 'dny' : 'dní'}`;
  return `<span class="tag probiha">${txt}</span>`;
}
// barevný kroužek za názvem bodu: jeden za každé usnesení, barva podle stavu
// (stejné třídy jako štítky u usnesení: hotovo = schváleno, zamitnuto, probiha, revokovano)
function jAgendaDotsHtml(a){
  const dots = (a._res || []).map(r => {
    if (r._revokedBy) return ['revokovano', 'Revokováno usnesením ' + r._revokedBy];
    return r._outcome ? [r._outcome.label === 'Revokuje' ? 'revokovano' : r._outcome.cls, r._outcome.label] : ['bez-stavu', 'Usnesení'];
  });
  if (a.rejected_vote) dots.push(['zamitnuto', 'Zamítnuto']);
  if (!dots.length) return '';
  return ' <span class="res-dots">' + dots.map(([cls, label]) => `<span class="res-dot res-dot--${cls}" role="img" aria-label="${jEscapeHtml(label)}" title="${jEscapeHtml(label)}"></span>`).join('') + '</span>';
}
// název bodu s detailem je odkaz, který bod otevře; obsahuje-li sám odkaz (parcela, jednání), nejde ho
// obalit dalším <a>, proto je to prvek s rolí odkazu
function jNazevBoduHtml(a, m, hasDetail){
  const text = jLinkedText(a.t || '');
  if (!hasDetail) return text;
  const href = jHashBodu(a.n);
  return text.includes('<a ') ? `<span class="agenda-nazev" role="link" tabindex="0" data-href="${href}">${text}</span>`
    : `<a class="agenda-nazev" href="${href}">${text}</a>`;
}
// řádky rozbaleného bodu nad výpisem usnesení, zarovnané vlevo: 1. délka projednávání · odkazy „Video h:mm:ss“ a „Textový
// přepis“ (pod ním se rozbaluje přepis), 2. tečky a počet usnesení
function jBodInfoHtml(a, m, isLongest, prepis, video, cast){   // cast 'hlava' = blok multimedia + přepis (stojí na začátku bodu), jinak ostatní řádky
  const tecky = jAgendaDotsHtml(a).trim();
  const n = (a._res || []).length;   // zamítnutý návrh má tečku, ale usnesení to není
  // „přijato 1 usnesení“ / „přijata 2–4 usnesení“ / „přijato 5 usnesení“; zamítnutý návrh usnesení nepřibývá
  const pocet = n ? `<span class="agenda-info-pocet">${jPrijatoUsneseni(n)}</span>`
    : (tecky || (m.links && m.links.minutes && !jIsVybor(m)) ? '<span class="agenda-info-pocet">Nebylo přijato žádné usnesení</span>' : '');
  const delka = a.duration_seconds != null ? `<span class="agenda-info-delka" title="Délka projednávání bodu${isLongest ? ' (nejdelší na tomto jednání)' : ''}">${jJednaloSeText(a.duration_seconds, isLongest)}</span>` : '';
  // délka projednávání a počet usnesení na jednom řádku, oddělené tečkou
  const udaje = [delka, pocet].filter(Boolean);
  const radek = udaje.length ? `<div class="agenda-info" hidden>${udaje.join('<span class="agenda-info-odd" aria-hidden="true">·</span>')}</div>` : '';
  const multimedia = jMultimediaHtml(a, m, prepis, video);
  if (cast === 'hlava') return multimedia + (prepis ? '<div class="agenda-prepis" hidden></div>' : '');
  return radek;
}
function jRenderAgendaList(m){
  if (jIsVybor(m) && (!m.agenda || !m.agenda.length)) {
    return '<p class="lede lede-sm" style="margin:8px 0; color:var(--ink-soft);">Zápis neuvádí program jednání.</p>';
  }
  if (!m.agenda || !m.agenda.length) {
    return m.resolutions.length
      ? '<div class="res-orphans">' + m.resolutions.map(r => jRenderResBlock(r, m)).join('') + '</div>'
      : '<p class="lede" style="margin:8px 0;">Program ani usnesení k tomuto jednání nejsou zveřejněné.</p>';
  }
  const items = m.agenda.map(a => {
    // body jdou rozbalit u jednání se zápisem nebo s přepisem; nemá-li bod popis, detail to řekne (i když má usnesení nebo přepis)
    const prepis = jMaPrepis(m, a);
    const hasDetail = prepis || !!(m.links && m.links.minutes);
    const ucast = jUcastBoduHtml(a);
    const maZapis = !!(m.links && m.links.minutes);
    const bezPopisu = !(a._vyborLinks || a.duvodova_zprava || ucast) && (maZapis || prepis);
    const isLongest = jJeNejdelsiBod(m, a);
    const zeZaznamu = jVideoId(m) ? 'z videozáznamu' : 'ze zvukového záznamu';
    return `
    <li class="agenda-item${hasDetail ? ' agenda-item--expandable' : ''}" data-bod="${jEscapeHtml(String(a.n))}">
      ${jBodInfoHtml(a, m, isLongest, prepis, hasDetail, 'hlava')}
      ${a.predkladatel ? `<div class="agenda-pred" hidden>${jOsobaHtml('Předkládá', a.predkladatel, true)}</div>` : ''}
      <div class="agenda-item-main">
        <a class="agenda-num agenda-permalink" href="${jHashBodu(a.n)}" title="Trvalý odkaz na tento bod">${jEscapeHtml(String(a.n))}.</a>
        <span class="agenda-text">${jNazevBoduHtml(a, m, hasDetail)}</span>
        <span class="agenda-konec">${jAgendaDotsHtml(a)}${a.duration_seconds != null ? `<span class="agenda-time" title="Délka projednávání bodu${isLongest ? ' (nejdelší na tomto jednání)' : ''}">${isLongest ? '🔥 ' : ''}${jFormatItemTime(a.duration_seconds)}</span>` : ''}</span>
      </div>
      ${a._vyborLinks ? `<div class="agenda-vybor" hidden>${jEscapeHtml(a._vyborLinks.label)} ${a._vyborLinks.meetings.map(v => `<a href="${jUrlJednani(v.id)}">${jFormatDate(v.date)}</a>`).join(', ')}</div>` : ''}
      ${a.duvodova_zprava ? `<div class="info-toggle-text" hidden>${jEscapeHtml(a.duvodova_zprava)}</div>` : ''}
      ${ucast ? `<div class="agenda-ucast" hidden>${ucast}</div>` : ''}
      ${bezPopisu ? `<p class="agenda-bez-popisu" hidden><span aria-hidden="true">⚠️</span> ${maZapis ? 'Zápis k tomuto bodu neuvádí důvodovou zprávu ani diskusi' + (prepis ? ', ale existuje k němu <a href="#" class="agenda-prepis-odkaz">strojový přepis textu</a> ' + zeZaznamu + '.' : '.') : 'Zápis z tohoto jednání není zveřejněný, k bodu existuje <a href="#" class="agenda-prepis-odkaz">strojový přepis textu</a> ' + zeZaznamu + '.'}</p>` : ''}
      ${jBodInfoHtml(a, m, isLongest, prepis, hasDetail)}
      ${(a._res && a._res.length) || a.rejected_vote ? `<div class="agenda-res-list${(a._res || []).filter(r => r.text).length + (a.rejected_vote ? 1 : 0) > 1 ? ' agenda-res-list--vice' : ''}">` + (a._res || []).map(r => jRenderResItem(r, m)).join('') + (a.rejected_vote ? jRenderRejectedVote(a.rejected_vote) : '') + '</div>' : ''}
    </li>
  `;
  }).join('');
  const unmatched = m._unmatchedRes && m._unmatchedRes.length
    ? `<p class="lede lede-sm" style="margin:14px 0 4px;">Usnesení nešlo jednoznačně přiřadit k bodu programu:</p>
       <div class="res-orphans">${m._unmatchedRes.map(r => jRenderResBlock(r, m)).join('')}</div>`
    : '';
  return `<ol class="agenda-list">${items}</ol>${unmatched}`;
}

// detail jednání výboru: hosté a odchody během jednání nad programem,
// usnesení/doporučení pod ním
function jRenderVyborGuests(m){
  const a = m.attendance || {};
  const g = a.guests || [];
  const guestsHtml = g.length
    ? `<p class="lede lede-sm" style="margin:2px 0 8px;"><strong>Hosté:</strong> ${g.map(x => jEscapeHtml(x.name) + (x.note ? ` <span style="color:var(--ink-soft);">(${jEscapeHtml(x.note)})</span>` : '')).join(', ')}</p>`
    : '';
  const noteP = t => `<p class="lede lede-sm" style="margin:2px 0 8px;">${t}</p>`;
  const arrivedHtml = (a.arrived_late || []).map(x =>
    noteP(`${jEscapeHtml(x.name)} ${jPrisel(x.name)} až v ${jEscapeHtml(x.time)}.`)).join('');
  const leftHtml = (a.left_early || []).map(x =>
    noteP(`${jEscapeHtml(x.name)} ${jOdesel(x.name)} ${x.time ? `z jednání v ${jEscapeHtml(x.time)}` : 'během jednání'}.`)).join('');
  const timeHtml = m.time && !m.duration_seconds
    ? noteP(`Začátek v ${jEscapeHtml(m.time)}${m.time_end ? `, konec v ${jEscapeHtml(m.time_end)}` : ''}.`)
    : (!m.time && m.time_end ? noteP(`Jednání skončilo v ${jEscapeHtml(m.time_end)}.`) : '');
  const venueHtml = m.venue ? noteP(`Místo: ${jEscapeHtml(m.venue)}.`) : '';
  const body = guestsHtml + arrivedHtml + leftHtml + venueHtml + timeHtml;
  return body ? `<div style="margin:0 0 12px;">${body}</div>` : '';
}
// počty hlasů komisí, výborů a školské rady: vypíšou se jen ty, které zápis uvádí
// (null = neuvedeno, nulu nedopočítávat)
function jVoteCounts(r){
  return [['pro', 'pro'], ['proti', 'proti'], ['zdrzel', 'zdržel se']]
    .filter(([k]) => r[k] != null).map(([k, l]) => `${l} ${r[k]}`).join(' · ');
}
function jVoteLine(r){
  const counts = jVoteCounts(r);
  if (!counts) return '<span class="meeting-count" style="color:var(--ink-soft);">hlasování zápis neuvádí</span>';
  const vn = r.vote_names || {};
  const t = k => vn[k] && vn[k].length ? vn[k].join(', ') : '';
  const title = [['pro', 'pro'], ['proti', 'proti'], ['zdrzel', 'zdržel se']]
    .filter(([k]) => t(k)).map(([k, l]) => `${l}: ${t(k)}`).join(' · ');
  return `<span class="meeting-count"${title ? ` title="${jEscapeHtml(title)}"` : ''}>${counts}</span>`;
}
// věcné shrnutí jednání komise z textu zápisu (komise často nehlasují,
// a bez shrnutí by u jednání bez usnesení nebylo vidět nic než program)
function jRenderKomiseSummary(m){
  if (!m.summary || !m.summary.length) return '';
  return `<p class="lede lede-sm" style="margin:14px 0 4px;"><strong>Z jednání</strong> (shrnutí ze zápisu):</p>
    <ul class="res-list">${m.summary.map(t => `<li>${jLinkedText(t)}</li>`).join('')}</ul>`;
}
function jRenderVyborResolutions(m){
  if (!m.resolutions.length) {
    if (jIsKomise(m)) {
      return '<p class="lede lede-sm" style="margin:10px 0 4px; color:var(--ink-soft);">Zápis neobsahuje žádné hlasované usnesení ani doporučení.</p>';
    }
    return '<p class="lede lede-sm" style="margin:10px 0 4px; color:var(--ink-soft);">Zápis neobsahuje žádné usnesení ani doporučení výboru.</p>';
  }
  return `<p class="lede lede-sm" style="margin:14px 0 4px;"><strong>Usnesení a doporučení ${jIsKomise(m) ? 'komise' : 'výboru'}</strong> (${jIsKomise(m) ? 'podle zápisu; u dotací sestavené z tabulky a hlasování' : 'doslovně podle zápisu'}):</p>
    <ul class="res-list">${m.resolutions.map(r => `<li>${r.n ? `<span class="hit-number">${jEscapeHtml(/^\d+$/.test(r.n) ? r.n + '.' : r.n)}</span> ` : ''}${jLinkedText(r.text || '').replace(/\n/g, '<br>')} ${jOutcomeBadgeHtml(r)} ${jVoteLine(r)}${r.note ? `<br><span class="meeting-count" style="color:var(--ink-soft);">Pozn.: ${jEscapeHtml(r.note)}</span>` : ''}</li>`).join('')}</ul>`;
}

// starší jednání z úřední desky: řádek = datum + název dokumentu, vpravo štítek
// „z úřední desky“, po rozkliknutí text usnesení / zápisu (jednani/starsi-jednani.json)
// barva hlavičky řádku podle typu jednání (jako bannery na Domů): Rada = bordó, Zastupitelstvo = modrá, ostatní = šedá rámečku
function jRowTypeClass(m){
  return m.type === 'Rada' ? ' meeting-row--rada' : m.type === 'Zastupitelstvo' ? ' meeting-row--zm' : ' meeting-row--other';
}

const jUstavujiciTag = m => jUstavujiciHtml(TERM_BOUNDARIES, m);

// záhlaví sbalené karty jednání: nahoře stáří · den v týdnu a datum (obyčejný text,
// žádný chip), pod ním název s číslem
const J_MESICE = ['ledna', 'února', 'března', 'dubna', 'května', 'června', 'července', 'srpna', 'září', 'října', 'listopadu', 'prosince'];
const J_DNY = ['neděle', 'pondělí', 'úterý', 'středa', 'čtvrtek', 'pátek', 'sobota'];
function jKartaNazev(m){
  // výbory, komise a ostatní orgány: jen název orgánu („Finanční výbor“, „Školská rada“), bez slova „Jednání“
  if (!m.number) return m.type || '';
  const telesa = m.bodies && m.bodies.length > 1 ? ' a ' + m.bodies.filter(b => b !== m.type).map(b => b.charAt(0).toLowerCase() + b.slice(1)).join(' a ') : '';
  if (telesa) return `${m.type}${telesa} č. ${m.number}`;
  return `${m.type === 'Rada' ? 'Rada města' : m.type} ${m.number}/${m.year || m.date.slice(0, 4)}`;
}
function jKartaChipy(m){
  const [y, mo, d] = m.date.split('-').map(Number);
  const now = new Date();
  const stari = Math.round((Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()) - Date.UTC(y, mo - 1, d)) / 86400000);
  let text = stari <= 0 ? relBudouci(m.date) || 'plánováno' : stari <= 14 ? relDatum(m.date) : '';
  if (stari === 0 && m.time) text += `, ${jEscapeHtml(m.time)}`;   // čas jen v den konání: „Dnes, 15:00“
  // budoucí jednání (ne dnešní): žlutě podbarvené „Bude se konat za 3 dny“
  const budouci = stari < 0 && text;
  const rel = text ? `<span class="meeting-rel${budouci ? ' meeting-rel--budouci' : ''}">${budouci ? 'Bude se konat ' : ''}${text}</span>` : '';
  const den = stari <= 7 ? J_DNY[new Date(Date.UTC(y, mo - 1, d)).getUTCDay()] + ' ' : '';
  return `<span class="meeting-chipy">${rel}<span class="meeting-datum">${den}${d}. ${J_MESICE[mo - 1]} ${y}</span>${jUstavujiciTag(m)}</span>`;
}

// Obsah detailu se skládá až při rozbalení řádku (jFillDetail) — sbalený seznam
// všech jednání tak zůstává malý a vykreslí se rychle
const J_ZDROJ = '<span class="meeting-links-zdroj">Zdroj:</span>';
// popisek odkazu v řádku „Zdroj“: stejná ikona odkazu ven jako na Usnesení; šipka „↗“ z dat se vypouští
const jZdrojPopis = text => text.replace(/\s*↗$/, '') + J_OUTLINK_ICON;
// odkaz na zápis rady a zastupitelstva se jmenuje podle jednání („Rada 42/2026“)
const jZdrojZapis = m => (m.type === 'Rada' || m.type === 'Zastupitelstvo') && m.number
  ? `${m.type} ${m.number}/${m.year || m.date.slice(0, 4)}` : 'Zápis';
function jStarsiDetailHtml(m){
  const notes = [];
  if (m._noviny) {
    notes.push('Strojový přepis stránky Pečeckých novin' + (m.ocr ? ' (sken, text vznikl rozpoznáním — OCR)' : '') + ': může obsahovat chyby v písmenech a vsuvky z okolních článků. Závazná je tištěná strana (odkaz níže).');
    if (m.text_note) notes.push(m.text_note);
  } else {
    if (m.ocr) notes.push('Text vznikl rozpoznáním skenu (OCR) a může obsahovat chyby v písmenech.');
    if (!m.file) notes.push('Na úřední desce je u tohoto dokumentu jen záznam bez přiloženého souboru.');
    if (m._arch) notes.push('Dokument pochází z archivu zápisů na starém webu města, ne z úřední desky.');
  }
  return `
        ${notes.length ? `<p class="lede lede-sm" style="margin:6px 0 10px; color:var(--ink-soft);">${jEscapeHtml(notes.join(' '))}</p>` : ''}
        ${m.text ? `<div class="starsi-text">${jLinkedText(m.text, m.id)}</div>` : ''}
        <div class="meeting-links">
          ${J_ZDROJ}
          <a class="toggle-details" href="${jEscapeHtml(m.links.minutes)}" target="_blank" rel="noopener" style="margin:0;">${jZdrojPopis(m._noviny ? jEscapeHtml(m.source) + ' (PDF)' : (m.doc_kind === 'zápis' ? 'Zápis' : 'Usnesení') + (m._arch ? ' v archivu města' : ' na úřední desce'))}</a>
        </div>`;
}

// délka schůze a počet usnesení rozbaleného jednání; zalomí se jen mezi údaji
function jSouhrnHtml(m){
  return [
    m.duration_seconds != null ? `Jednalo se ${jFormatDuration(m.duration_seconds)}` : '',
    jPocetUsneseni(m)
  ].filter(Boolean).map(t => `<span style="white-space:nowrap;">${t}</span>`).join(' · ');
}

// detail jednání: blok „Stručně“ (témata jako na kartě na Domů) je vidět vždy, na široké obrazovce v levém
// sloupci, který se při posouvání přilepí.
// Vedle nich (na úzké pod nimi) je program; pod body „Stručně“ jsou tlačítka na video a audio.
// Má jednání levý sloupec „Stručně“? Pak v něm je i datum, název a avatary (jHlavaLevehoSloupceHtml), ne v záhlaví stránky.
const jMaLevySloupec = m => !m._starsi && !!(J_SHRNUTI[jSlugForMeeting(m)] || {}).temata;
// datum, název, upozornění a avatary jako na kartě jednání na Domů
function jHlavaLevehoSloupceHtml(m){
  const future = jIsFutureMeeting(m.date);
  const hotove = jAttendanceAvatarsHtml(m, true, true);
  const avatary = hotove || (!(m.links || {}).minutes && !jFormatAttendance(m) ? jRoleAvatarsHtml(m, true) : '');
  const bezZapisu = !future && !(m.links || {}).minutes
    ? '<p class="jd-bez-zapisu"><span class="no-minutes-warning">Zápis zatím není <span class="zapis-odhad">(bývá do týdne)</span></span></p>' : '';
  return `<div class="jd-hlava">
        ${jKartaChipy(m)}
        <h3 class="jd-hlava-nazev">${jEscapeHtml(jKartaNazev(m))}</h3>
        ${bezZapisu}
        ${avatary ? `<div class="banner-avatars rada-avatars">${avatary}</div>` : ''}
        </div>`;
}
// předchozí a další jednání (podle data, všech typů); sousedi počítá build (`sousedi` v data.json)
function jSousediHtml(sousedi){
  // další (novější) jednání vlevo se šipkou ←, předchozí (starší) vpravo se šipkou →; plný název je v tooltipu
  const odkaz = (x, trida, rel, text) => {
    const nazev = x.type && x.number ? jKartaNazev(x) : (x.doc_title || x.type || '');
    const plny = `${nazev} (${jFormatDate(x.date)})`;
    return `<a class="jd-soused jd-soused--${trida}" href="/jednani/${x.id}/" rel="${rel}" title="${jEscapeHtml(plny)}">${text}</a>`;
  };
  const p = sousedi && sousedi.predchozi, d = sousedi && sousedi.dalsi;
  if (!p && !d) return '';
  return `<nav class="jd-sousedi" aria-label="Další jednání">${d ? odkaz(d, 'dalsi', 'next', '← Další jednání') : ''}${p ? odkaz(p, 'predchozi', 'prev', 'Předchozí jednání →') : ''}</nav>`;
}
// článek: za perexem tlačítko „Zobrazit celý článek“, zbytek je sbalený (rozbalení bodu programu ho nemění)
function jClanekSbalenyHtml(clanek){
  const i = clanek.indexOf('class="zaznam-clanek-perex"');
  const konec = i < 0 ? -1 : clanek.indexOf('</p>', i);
  const zavrit = clanek.lastIndexOf('</div>');
  if (konec < 0 || zavrit < konec) return clanek;
  const po = konec + 4;
  return clanek.slice(0, po)
    + '<button type="button" class="jd-clanek-toggle" aria-expanded="false" aria-controls="jd-clanek-zbytek"><img src="/img/peckybot/ikona-64.png" alt="" width="20" height="20">Zobrazit celý článek</button>'
    + '<div class="jd-clanek-zbytek" id="jd-clanek-zbytek" hidden>' + clanek.slice(po, zavrit) + '</div>'
    + clanek.slice(zavrit);
}
// rozbalí / sbalí zbytek článku (tlačítko „Zobrazit celý článek“ je vidět jen u sbaleného)
function jClanekNastav(rozbalit){
  const zbytek = document.getElementById('jd-clanek-zbytek'), tl = document.querySelector('.jd-clanek-toggle');
  if (!zbytek || !tl) return;
  zbytek.hidden = !rozbalit;
  tl.hidden = rozbalit;
  tl.setAttribute('aria-expanded', rozbalit ? 'true' : 'false');
}
function jDetailPanelyHtml(m, slug, programHtml){
  const s = J_SHRNUTI[slug] || {};
  // článek (AI) je v pravém sloupci nad Programem, stejná bílá karta s nadpisem a čárou
  const clanekKarta = s.clanek
    ? `<div class="jd-karta jd-clanek-karta">${jClanekSbalenyHtml(s.clanek)}</div>`
    : '';
  const hlavni0 = clanekKarta + programHtml;
  if (!s.temata) return `<div class="jd">${hlavni0}</div>`;
  const souhrn = jSouhrnHtml(m), zaznamy = jZaznamyHtml(m);
  const zdroje = jZdrojeOdkazy(m);
  const sdilet = (m.type === 'Rada' || m.type === 'Zastupitelstvo')
    ? `<a class="jd-sdilet" href="/jednani/insta.html#${slug}" title="Obrázek jednání pro sociální sítě">${J_SHARE_ICON}Sdílet</a>` : '';
  // „Stručně“ se ukáže jen tam, kde není článek (ten témata nahrazuje); délka, usnesení, zdroje a sdílení jsou
  // v hlavním sloupci až za kartou Program (v kódu i na mobilu tedy nad patičkou a odkazy na sousední jednání)
  const podProgramem = (souhrn || zdroje.length || sdilet)
    ? `<div class="jd-pod-programem">
        ${souhrn ? `<p class="jd-souhrn">${souhrn}</p>` : ''}
        ${zdroje.length ? `<h4 class="jd-zdroje-nadpis">Zdroje</h4><ul class="jd-zdroje">${zdroje.map(a => `<li>${a}</li>`).join('')}</ul>` : ''}
        ${sdilet}
        </div>` : '';
  return `
        <div class="jd jd--sloupce">
        <div class="jd-temata-blok">
        ${jHlavaLevehoSloupceHtml(m)}
        ${s.clanek ? '' : `<h4 class="jd-nadpis">Stručně</h4>
        <ul class="jd-temata">${s.temata.replace(/<p>/g, '<li>').replace(/<\/p>/g, '</li>')}</ul>`}
        ${zaznamy ? `<div class="jd-cta">${zaznamy}</div>` : ''}
        </div>
        <div class="jd-hlavni">${hlavni0}${podProgramem}</div>
        </div>`;
}
// video jednání: číslo z links.youtube, jinak links.livestream (tvary watch?v=…, youtu.be/…, youtube.com/live/…)
// odkazy na zdroje jednání (pozvánka, zápis, usnesení); v levém sloupci jsou z nich odrážky, jinak řádek pod programem
function jZdrojeOdkazy(m){
  const future = jIsFutureMeeting(m.date), isToday = jIsTodayMeeting(m.date), vybor = jIsVybor(m);
  return [
    (future || isToday) && m.links.invitation ? `<a href="${m.links.invitation}" target="_blank" rel="noopener" title="Zdrojový web někdy odkaz z cizí stránky blokuje a otevře jen úvodní stránku archivu — zkuste prosím znovu, případně vyhledejte jednání přímo na usneseni.cz.">${jZdrojPopis('Pozvánka PDF')}</a>` : '',
    m.links.minutes ? `<a href="${m.links.minutes}" target="_blank" rel="noopener">${jZdrojPopis(m.links.minutes_label || (vybor ? 'Zápis (PDF, pecky.cz)' : jZdrojZapis(m)))}</a>` : '',
    ...(m.links.minutes_more || []).map(x => `<a href="${x.url}" target="_blank" rel="noopener">${jZdrojPopis(jEscapeHtml(x.label) + ' (PDF)')}</a>`),
    m.links.resolutions ? `<a href="${m.links.resolutions}" target="_blank" rel="noopener">${jZdrojPopis('Všechna přijatá usnesení')}</a>` : '',
    ...(m.links.souvisejici || []).map(x => `<a href="${x.url}" target="_blank" rel="noopener">${jZdrojPopis(jEscapeHtml(x.label))}</a>`),
    // výřez článku z Pečeckých novin (noviny/zastupitelstvo.json): klik otevře celoobrazovkové okno s obrázkem (jNovinyClanekOkno)
    m._novinyClanek ? `<a class="jd-noviny-clanek" href="${m._novinyClanek.obraz}" data-obraz="${m._novinyClanek.obraz}" data-popis="Pečecké noviny ${m._novinyClanek.cislo}, strana ${m._novinyClanek.strana}">Článek v Pečeckých novinách</a>` : ''
  ].filter(Boolean);
}
// celoobrazovkové okno s výřezem článku z novin (styl jako okno článku na Domů, tlačítko „Zavřít“)
function jNovinyClanekOkno(a){
  let d = document.getElementById('jd-noviny-okno');
  if (!d) {
    d = document.createElement('dialog');
    d.className = 'zaznam-clanek jd-noviny-okno';
    d.id = 'jd-noviny-okno';
    d.setAttribute('aria-label', 'Článek v Pečeckých novinách');
    d.innerHTML = '<button type="button" class="zaznam-clanek-zavrit" autofocus>✕ Zavřít</button>'
      + '<div class="zaznam-clanek-obsah"><p class="jd-noviny-popis"></p><img alt=""></div>';
    document.body.appendChild(d);
    d.querySelector('.zaznam-clanek-zavrit').addEventListener('click', () => d.close());
    d.addEventListener('click', e => { if (e.target === d) d.close(); });
  }
  d.querySelector('.jd-noviny-popis').textContent = a.dataset.popis;
  const img = d.querySelector('img');
  img.src = a.dataset.obraz;
  img.alt = 'Výřez z článku o zasedání: ' + a.dataset.popis;
  d.showModal();
}
function jDetailHtml(m){
  if (m._starsi) return jStarsiDetailHtml(m);
  const future = jIsFutureMeeting(m.date);
  const isToday = jIsTodayMeeting(m.date);
  const vybor = jIsVybor(m);
  const slug = jSlugForMeeting(m);
  const detailTopHtml = vybor ? jRenderVyborGuests(m) : '';
  return `
        ${m.video_note ? `<p class="lede lede-sm" style="margin:6px 0 10px; color:var(--burgundy);">⚠ ${jEscapeHtml(m.video_note)}</p>` : ''}
        ${jDetailPanelyHtml(m, slug, `
        <div class="jd-karta jd-program">
        ${jHlavaProgramuHtml()}
        ${detailTopHtml}
        ${jRenderAgendaList(m)}
        ${jIsKomise(m) ? jRenderKomiseSummary(m) : ''}
        ${vybor ? jRenderVyborResolutions(m) : ''}
        ${jStrankovaniHtml()}
        </div>`)}
        ${jMaLevySloupec(m) ? '' : `<div class="meeting-links">
          ${((future || isToday) && m.links.invitation) || m.links.minutes || (m.links.minutes_more || []).length || m.links.resolutions || (m.links.souvisejici || []).length ? J_ZDROJ : ''}
          ${jZdrojeOdkazy(m).join('')}
          ${(m.type === 'Rada' || m.type === 'Zastupitelstvo') ? `<a class="meeting-share" href="/jednani/insta.html#${slug}" title="Obrázek jednání pro sociální sítě" aria-label="Sdílet jednání jako obrázek"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12v7a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-7"/><path d="M16 6l-4-4-4 4"/><path d="M12 2v13"/></svg></a>` : ''}
        </div>`}`;
}

// Přilepená hlavička programu má rovné rohy, jinak by v zaoblení prosvítal text pod ní
function jPrepocitejLepky(){
  document.querySelectorAll('#jednani-results .jd-program-hlava').forEach(hlava => {
    const styl = getComputedStyle(hlava);
    hlava.classList.toggle('jd-program-hlava--prilepena', styl.position === 'sticky'
      && hlava.getBoundingClientRect().top - hlava.parentElement.getBoundingClientRect().top > 1);
  });
}
let jLepkyCekaji = false;
function jNaplanujLepky(){
  if (jLepkyCekaji) return;
  jLepkyCekaji = true;
  requestAnimationFrame(() => { jLepkyCekaji = false; jPrepocitejLepky(); });
}
window.addEventListener('scroll', jNaplanujLepky, {passive: true});
window.addEventListener('resize', jNaplanujLepky);

// počet usnesení do záhlaví karty. Rada a ZM mají v datech jen přijatá usnesení. U výborů, komisí
// a školské rady se počítají ta s `adopted: true`; neuvádí-li zápis u některého hlasování
// (`adopted: null`), nejde říct, kolik jich prošlo, a uvede se jen počet usnesení v zápisu
// „přijato 1 usnesení“ / „přijata 2–4 usnesení“ / „přijato 5 usnesení“ (podle počtu)
function jPrijatoUsneseni(n){
  return `${n >= 2 && n <= 4 ? 'přijata' : 'přijato'} ${n} usnesení`;
}
// počty bere ze seznamu (n_usneseni, n_prijato, n_bez_vysledku), ne z usnesení — ta se stahují až s detailem
function jPocetUsneseni(m){
  const n = m.n_usneseni || 0;
  if (!n) return '';
  if (!jIsVybor(m)) return jPrijatoUsneseni(n);
  if (m.n_bez_vysledku) return `${n} usnesení v zápisu`;
  return jPrijatoUsneseni(m.n_prijato || 0);
}

// zvukový záznam: jen přímý odkaz na mp3 (u starších jednání je v links.audio jen zástupná adresa bez souboru)
// plná ikona reproduktoru (sound) u časů v přepisu
// kulatá tlačítka (CTA) se záznamem jednání: Video na YouTube (u budoucího zastupitelstva Živé vysílání) a Audio.
// Záznam jednání se přehrává přímo na stránce (vložený přehrávač YouTube, bez cookies); bez rozpoznatelného
// ID videa zůstává odkaz na YouTube. Audio vede na mp3
function jZaznamyHtml(m){
  const future = jIsFutureMeeting(m.date);
  const videoUrl = m.links.youtube || m.links.livestream || '';   // po skončení přenosu je záznam na stejné URL jako živé vysílání
  const yt = '<img src="/img/favicons/youtube-com.png" alt="" width="16" height="16" loading="lazy">';
  const livestreamHtml = future && m.type === 'Zastupitelstvo' && m.links.livestream && m.time
    ? `<a class="meeting-cta" href="${m.links.livestream}" target="_blank" rel="noopener">${yt}Živé vysílání od ${jEscapeHtml(m.time)}</a>`
    : '';
  const videoId = jVideoId(m);
  const videoHtml = !future && videoUrl
    ? (videoId
      ? `<div class="jd-video"><iframe src="https://www.youtube-nocookie.com/embed/${videoId}?rel=0&amp;enablejsapi=1&amp;origin=${encodeURIComponent(location.origin)}" title="Záznam jednání na YouTube" loading="lazy" allow="accelerometer; autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>`
      : `<a class="meeting-cta" href="${videoUrl}" target="_blank" rel="noopener">${yt}Video na YouTube${J_OUTLINK_ICON}</a>`)
    : '';
  const audioUrl = jAudioUrl(m);
  const audioHtml = audioUrl
    ? `<a class="meeting-cta meeting-audio" href="${jEscapeHtml(audioUrl)}" target="_blank" rel="noopener" title="Zvukový záznam jednání (mp3)">${J_ZVUK}Audio</a>`
    : '';
  // přepis záznamu: otevře první bod programu, který ho má, a rozbalí v něm „Text“
  const prepisHtml = !future && (m.agenda || []).some(a => jMaPrepis(m, a))
    ? `<button type="button" class="meeting-cta meeting-prepis" title="Experimentální funkce! Přepis audio záznamu">${J_TEXT_IKONA}Textový přepis</button>`
    : '';
  return livestreamHtml + videoHtml + audioHtml + prepisHtml;
}

// rozbalí/sbalí detail bodu (důvodová zpráva, usnesení). Rozbalený smí být jen jeden bod a ostatní
// se úplně skryjí (.agenda-list--jeden); sbalením se vrátí celý program
function jSetAgendaItem(li, show){
  if (!li.classList.contains('agenda-item--expandable')) return;
  const list = li.closest('.agenda-list');
  let prepisOtevren = false;   // přepnutí na jiný bod nechá přepis otevřený, má-li ho i nový bod
  if (show) list.querySelectorAll(':scope > .agenda-item--expanded').forEach(x => {
    if (x === li) return;
    const pr = x.querySelector(':scope > .agenda-prepis');
    if (pr && !pr.hidden && !pr.dataset.zavira) prepisOtevren = true;
    jSetAgendaItem(x, false);
  });
  list.classList.toggle('agenda-list--jeden', show);
  const dzText = li.querySelector(':scope > .info-toggle-text');
  if (dzText) dzText.hidden = !show;
  const pred = li.querySelector(':scope > .agenda-pred');
  if (pred) pred.hidden = !show;
  li.querySelectorAll(':scope > .agenda-info, :scope > .multimedia').forEach(x => { x.hidden = !show; });
  const prepis = li.querySelector(':scope > .agenda-prepis');
  if (prepis && !show) {   // sbaleným bodem se sbalí i přepis
    prepis.hidden = true;
    li.querySelector('.agenda-prepis-tl').setAttribute('aria-expanded', 'false');
  }
  if (show && prepisOtevren && prepis && prepis.hidden) {
    const tlPrepis = li.querySelector('.agenda-prepis-tl');
    if (tlPrepis) jPrepniPrepis(tlPrepis);
  }
  const vybor = li.querySelector(':scope > .agenda-vybor');
  if (vybor) vybor.hidden = !show;
  const bez = li.querySelector(':scope > .agenda-bez-popisu');
  if (bez) bez.hidden = !show;
  const ucastBodu = li.querySelector(':scope > .agenda-ucast');
  if (ucastBodu) ucastBodu.hidden = !show;
  li.querySelectorAll('.agenda-res-list .info-toggle-text').forEach(t => { t.hidden = !show; });
  if (!show) li.querySelectorAll('.agenda-res--otevreno').forEach(x => jResToggle(x, false));   // po sbalení bodu jsou usnesení zase jen v textu
  li.classList.toggle('agenda-item--expanded', show);
  jHlavaProgramu(list);
}
// usnesení pod bodem: šedý blok s textem (.res-telo) přepíná zbylé informace (hlasování, termín, zdroj)
function jResToggle(res, show){
  if (show === undefined) show = !res.classList.contains('agenda-res--otevreno');
  res.classList.toggle('agenda-res--otevreno', show);
  const telo = res.querySelector('.res-telo');
  if (telo) telo.setAttribute('aria-expanded', show ? 'true' : 'false');
}
document.addEventListener('click', e => {
  const telo = e.target.closest && e.target.closest('.agenda-res--toggle .res-telo');
  if (!telo || e.target.closest('a, button')) return;
  if (window.getSelection && String(window.getSelection())) return;   // označování textu usnesení nepřepíná
  jResToggle(telo.closest('.agenda-res'));
});
document.addEventListener('keydown', e => {
  if ((e.key !== 'Enter' && e.key !== ' ') || !e.target.classList || !e.target.matches('.agenda-res--toggle .res-telo')) return;
  e.preventDefault();
  jResToggle(e.target.closest('.agenda-res'));
});
// po rozbalení, sbalení i přechodu na jiný bod doroluje na začátek karty s programem
function jUkazBod(li){
  (li.closest('.jd-program') || li).scrollIntoView({behavior: 'smooth', block: 'start'});
}
// body programu, kterými procházejí šipky v hlavičce
function jBodyKProchazeni(list){ return [...list.querySelectorAll(':scope > .agenda-item--expandable')]; }
// hlavička bílé karty: text „Program“ se nemění; s rozbaleným bodem je z něj odkaz zpět na celý program,
// za ním číslo bodu a na konci řádku šipky
function jHlavaProgramu(list){
  const karta = list.closest('.jd-program');
  if (!karta) return;
  const li = list.querySelector(':scope > .agenda-item--expanded');
  if (li) jClanekNastav(false);   // otevřený bod a rozbalený článek se vylučují
  karta.querySelector('.jd-bod-ovladani').hidden = !li;
  jStrankovani(list, li);
  // bez href je „Program“ obyčejný nadpis
  const odkaz = karta.querySelector('.jd-nadpis-odkaz'), cislo = karta.querySelector('.jd-nadpis-bod');
  cislo.hidden = !li;
  cislo.textContent = li ? 'bod č. ' + li.dataset.bod : '';
  if (!li) { odkaz.removeAttribute('href'); odkaz.removeAttribute('title'); return; }
  odkaz.href = jHashBodu(null);
  odkaz.title = 'Zavřít bod a zobrazit celý program';
  const body = jBodyKProchazeni(list), i = body.indexOf(li);
  karta.querySelectorAll('[data-bod-akce="predchozi"]').forEach(b => { b.disabled = i <= 0; });
  karta.querySelectorAll('[data-bod-akce="dalsi"]').forEach(b => { b.disabled = i >= body.length - 1; });
}
// pod kartou Program řada kuliček: která z bodů je rozbalený (jen s otevřeným bodem); klik na kuličku bod otevře
function jStrankovani(list, li){
  const karta = list.closest('.jd-program');
  const box = karta && karta.querySelector(':scope > .jd-strankovani');
  if (!box) return;
  box.hidden = !li;
  const kulicky = box.querySelector('.jd-kulicky');
  if (!li) { kulicky.textContent = ''; return; }
  const body = jBodyKProchazeni(list);
  kulicky.innerHTML = body.map(b => `<button type="button" class="jd-kulicka${b === li ? ' jd-kulicka--aktivni' : ''}" data-bod="${jEscapeHtml(b.dataset.bod)}" aria-label="Bod č. ${jEscapeHtml(b.dataset.bod)}"${b === li ? ' aria-current="true"' : ''}></button>`).join('');
}
// stránkování na konci karty Program (s otevřeným bodem): tlačítka předchozí / další bod a mezi nimi kuličky bodů
function jStrankovaniHtml(){
  const tl = (akce, popis, d) => `<button type="button" class="jd-bod-tl" data-bod-akce="${akce}" title="${popis}" aria-label="${popis}"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${d}"/></svg></button>`;
  return `<div class="jd-strankovani" role="group" aria-label="Body jednání" hidden>${tl('predchozi', 'Předchozí bod', 'M15 5l-7 7 7 7')}<div class="jd-kulicky"></div>${tl('dalsi', 'Další bod', 'M9 5l7 7-7 7')}</div>
        `;
}
function jHlavaProgramuHtml(){
  const ikona = d => `<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${d}"/></svg>`;
  const tl = (akce, popis, d) => `<button type="button" class="jd-bod-tl" data-bod-akce="${akce}" title="${popis}" aria-label="${popis}">${ikona(d)}</button>`;
  return `<div class="jd-program-hlava"><h4 class="jd-nadpis" aria-live="polite"><a class="jd-nadpis-odkaz" data-bod-akce="zavrit">Program</a> <span class="jd-nadpis-bod" hidden></span></h4>
            <span class="jd-bod-ovladani" hidden>${tl('predchozi', 'Předchozí bod', 'M15 5l-7 7 7 7')}${tl('dalsi', 'Další bod', 'M9 5l7 7-7 7')}</span></div>`;
}

function jDetailPripoj(){

document.getElementById('jednani-results').addEventListener('keydown', (e) => {
  if (e.key !== 'Enter' || !e.target.matches('span.agenda-nazev')) return;
  e.preventDefault();
  e.target.click();
});
// ovládání v hlavičce programu: předchozí / další bod; odkaz „Program“ bod zavře
document.getElementById('jednani-results').addEventListener('click', (e) => {
  const tl = e.target.closest('.jd-bod-tl, a.jd-nadpis-odkaz[href]');
  if (!tl) return;
  if (tl.matches('a')) {
    if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;   // nová karta apod.
    e.preventDefault();
  }
  const list = tl.closest('.jd-program').querySelector('.agenda-list');
  const li = list.querySelector(':scope > .agenda-item--expanded');
  if (!li) return;
  const akce = tl.dataset.bodAkce;
  const body = jBodyKProchazeni(list);
  const cil = akce === 'zavrit' ? li : body[body.indexOf(li) + (akce === 'dalsi' ? 1 : -1)];
  if (!cil) return;
  jSetAgendaItem(cil, akce !== 'zavrit');
  jUkazBod(cil);
  const row = tl.closest('.meeting-row');
  history.replaceState(null, '', jHashBodu(akce === 'zavrit' ? null : cil.dataset.bod));
});

document.getElementById('jednani-results').addEventListener('click', (e) => {
  const k = e.target.closest('.jd-kulicka');
  if (!k) return;
  const list = k.closest('.jd-program').querySelector('.agenda-list');
  const cil = jBodyKProchazeni(list).find(b => b.dataset.bod === k.dataset.bod);
  if (!cil || k.classList.contains('jd-kulicka--aktivni')) return;
  jSetAgendaItem(cil, true);
  jUkazBod(cil);
  history.replaceState(null, '', jHashBodu(cil.dataset.bod));
});

// klávesnice: ←/→ přeskočí na předchozí/další bod programu (→ bez otevřeného bodu otevře první; ← na prvním a → na posledním bodu
// se vrátí na celý program; ← bez otevřeného bodu stránku jednání zavře), ↑/↓ s otevřeným bodem nejdřív vrátí celý program.
// Mimo pole formulářů, posuvník přehrávače a se stisknutým modifikátorem se klávesy chovají jako obvykle (posun stránky).
document.addEventListener('keydown', (e) => {
  if (e.defaultPrevented || e.altKey || e.ctrlKey || e.metaKey || e.shiftKey) return;
  if (!['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight'].includes(e.key)) return;
  const t = e.target;
  if (t && t.closest && t.closest('input, textarea, select, [contenteditable], [role="slider"], [role="listbox"], audio, video')) return;
  const otevrene = document.querySelector('#jednani-results .meeting-row--expanded');
  if (!otevrene) return;
  if (e.key === 'ArrowUp' || e.key === 'ArrowDown') {
    const otevrenyBod = otevrene.querySelector('.jd-program .agenda-list > .agenda-item--expanded');
    if (!otevrenyBod) return;   // bez otevřeného bodu šipky posouvají stránku
    e.preventDefault();
    jSetAgendaItem(otevrenyBod, false);
    jUkazBod(otevrenyBod);
    history.replaceState(null, '', jHashBodu(null));
    return;
  }
  const list = otevrene.querySelector('.jd-program .agenda-list');
  const li = list && list.querySelector(':scope > .agenda-item--expanded');
  const dalsi = e.key === 'ArrowRight';
  e.preventDefault();
  if (!li && !dalsi) { jZavritStranku(); return; }   // ← na jednání bez otevřeného bodu ho zavře
  jBodKrok(otevrene, dalsi);
});

// přesun na předchozí/další bod otevřeného jednání (klávesnice, swipe); na prvním bodu směrem zpět a na posledním dopředu
// se vrátí celý program
function jBodKrok(radek, dalsi){
  const list = radek.querySelector('.jd-program .agenda-list');
  if (!list) return;
  const li = list.querySelector(':scope > .agenda-item--expanded');
  const body = jBodyKProchazeni(list);
  if (!body.length) return;
  const idx = li ? body.indexOf(li) : -1;
  if (li && (dalsi ? idx === body.length - 1 : idx === 0)) {
    jSetAgendaItem(li, false);
    jUkazBod(li);
    history.replaceState(null, '', jHashBodu(null));
    return;
  }
  const cil = li ? body[idx + (dalsi ? 1 : -1)] : body[0];
  if (!cil) return;
  jSetAgendaItem(cil, true);
  jUkazBod(cil);
  history.replaceState(null, '', jHashBodu(cil.dataset.bod));
}

// dotyk: swipe doleva = další bod, doprava = předchozí (jen s otevřeným bodem; na prvním/posledním bodu zpět na program).
// Vodorovné posuvné prvky (přehrávač, posuvník, tabulky) swipe nepřepínají
(function(){
  let z = null;
  const vyloucit = 'input, textarea, select, audio, video, [role="slider"], .audio-mini, table, .agenda-prepis';
  const vysledky = document.getElementById('jednani-results');
  vysledky.addEventListener('touchstart', e => {
    z = null;
    const karta = e.target.closest && e.target.closest('.jd-program');
    if (!karta || e.touches.length !== 1 || e.target.closest(vyloucit)) return;
    if (!karta.querySelector('.agenda-list > .agenda-item--expanded')) return;
    const t = e.touches[0];
    z = {x: t.clientX, y: t.clientY, cas: Date.now(), karta};
  }, {passive: true});
  vysledky.addEventListener('touchend', e => {
    if (!z) return;
    const t = e.changedTouches[0], dx = t.clientX - z.x, dy = t.clientY - z.y, karta = z.karta, trvani = Date.now() - z.cas;
    z = null;
    if (Math.abs(dx) < 50 || Math.abs(dx) < 1.5 * Math.abs(dy) || trvani > 800) return;
    if (window.getSelection && String(window.getSelection())) return;
    jBodKrok(karta.closest('.meeting-row'), dx < 0);
  }, {passive: true});
  vysledky.addEventListener('touchcancel', () => { z = null; }, {passive: true});
})();

// bod jednání otevírá klik do jeho bloku (odkaz), zavírá odkaz „Program“ v hlavičce karty
document.getElementById('jednani-results').addEventListener('click', (e) => {
  // číslo bodu je trvalý odkaz: rozbalí bod a nastaví hash (Ctrl/Cmd/prostřední tlačítko nechá prohlížeči)
  const perma = e.target.closest('.agenda-permalink');
  if (perma) {
    if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    const li = perma.closest('.agenda-item');
    jSetAgendaItem(li, true);
    jUkazBod(li);
    history.replaceState(null, '', perma.getAttribute('href'));
    return;
  }
  // bod otevírá klik kamkoli do jeho bloku; ostatní odkazy v bloku (video, parcela, jednání) dělají svoje
  const blok = e.target.closest('.agenda-item--expandable:not(.agenda-item--expanded) > .agenda-item-main');
  if (blok) {
    const nazev = blok.querySelector('.agenda-nazev');
    const vnitrni = e.target.closest('a');
    if (vnitrni && vnitrni !== nazev) return;
    if (!e.target.closest('.agenda-nazev') && String(window.getSelection())) return;   // označování textu
    if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    const li = blok.closest('.agenda-item');
    jSetAgendaItem(li, true);
    jUkazBod(li);
    const row = li.closest('.meeting-row');
    history.replaceState(null, '', jHashBodu(li.dataset.bod));
    return;
  }
  const prepisOdkaz = e.target.closest('.agenda-prepis-odkaz');   // věta „…existuje k němu strojový přepis“ rozbalí / sbalí přepis
  if (prepisOdkaz) {
    e.preventDefault();
    const tl0 = prepisOdkaz.closest('.agenda-item').querySelector('.agenda-prepis-tl');
    if (tl0) jPrepniPrepis(tl0);
    return;
  }
  const prepisTl = e.target.closest('.agenda-prepis-tl');
  if (prepisTl) { jPrepniPrepis(prepisTl); return; }
  const prepisVse = e.target.closest('.meeting-prepis');   // tlačítko „Textový přepis“ pod záznamem jednání
  if (prepisVse) {
    const tl1 = prepisVse.closest('.meeting-row').querySelector('.agenda-item .agenda-prepis-tl');
    if (!tl1) return;
    const li1 = tl1.closest('.agenda-item');
    jSetAgendaItem(li1, true);
    if (li1.querySelector(':scope > .agenda-prepis').hidden) jPrepniPrepis(tl1);
    jUkazBod(li1);
    history.replaceState(null, '', jHashBodu(li1.dataset.bod));
    return;
  }
  const btn = e.target.closest('.info-icon');
  if (!btn) return;
  const textEl = btn.parentElement.querySelector('.info-toggle-text');
  if (textEl) textEl.hidden = !textEl.hidden;
});

jMmKontext = li => {   // bod programu a jednání pro přepis a přehrávač (assets/helpers.js)
  const row = li.closest('.meeting-row');
  const m = JEDNANI_DB.meetings.find(x => (x.uuid || x.id) === row.dataset.uuid);
  return {m, a: (m.agenda || []).find(x => String(x.n) === li.dataset.bod)};
};
document.getElementById('jednani-results').addEventListener('click', jAudioKlik);
document.getElementById('jednani-results').addEventListener('click', jVideoKlik);
}

// ===== Stránka jednání (jednani/<id>/index.html) =====
// Šipka vlevo na jednání bez otevřeného bodu vrací na předchozí stránku (jinak na seznam jednání).
function jZavritStranku(){
  let zWebu = false;
  try { zWebu = new URL(document.referrer).origin === location.origin; } catch (e) { /* bez předchozí stránky */ }
  if (zWebu && history.length > 1) history.back(); else location.href = '/jednani/';
}

// Rozbalená karta jednání: záhlaví (stáří, datum, název, účast) a detail se stejným obsahem a vzhledem
// jako dřív rozbalená karta v seznamu
function jStrankaHtml(m){
  const slug = jSlugForMeeting(m);
  const future = jIsFutureMeeting(m.date), isToday = jIsTodayMeeting(m.date);
  const nazev = m._starsi ? m.doc_title : jKartaNazev(m);
  const levy = jMaLevySloupec(m);   // datum, název a avatary jsou pak v levém sloupci, záhlaví odpadá
  const avatary = jAttendanceAvatarsHtml(m, true)
    || (!m._starsi && !(m.links || {}).minutes && !jFormatAttendance(m) ? jRoleAvatarsHtml(m) : '');
  const ucast = avatary ? `<span class="people-avatars meeting-row-avatars">${avatary}</span>`
    : (jFormatAttendance(m) ? `<span class="meeting-count">${jEscapeHtml(jFormatAttendance(m))}</span>` : '');
  const chybiZapis = !m._starsi && !future && !(m.links || {}).minutes;
  const bezZapisu = chybiZapis ? '<span class="no-minutes-warning">Zápis zatím není <span class="zapis-odhad">(bývá do týdne)</span></span>' : '';
  const souhrn = m.ma_temata || m._starsi ? '' : jSouhrnHtml(m);
  const upozorneni = bezZapisu + (m.ma_temata || m._starsi ? '' : jZaznamyHtml(m));
  return `<div class="meeting-list"><div class="meeting-row meeting-row--expanded${jRowTypeClass(m)}${future ? ' meeting-row--future' : ''}${isToday ? ' meeting-row--today' : ''}" data-uuid="${jEscapeHtml(m.uuid || m.id)}" data-slug="${slug}">
    ${levy ? '' : `<div class="meeting-row-main">
      <span class="meeting-label">
        ${jKartaChipy(m)}
        <span class="meeting-permalink"><span class="meeting-name">${jEscapeHtml(nazev)}</span></span>
      </span>
      ${ucast || souhrn ? `<span class="meeting-info">${ucast}${souhrn ? `<span class="meeting-duration meeting-duration--own">${souhrn}</span>` : ''}</span>` : ''}
      ${upozorneni ? `<span class="meeting-upozorneni">${upozorneni}</span>` : ''}
    </div>`}
    <div class="meeting-row-detail">${m._starsi ? jStarsiDetailHtml(m) : jDetailHtml(m)}</div>
  </div></div>`;
}

// odkaz z hledání v přepisu (#bod-7&p=3&q=slovo): otevře přepis bodu, doroluje na odstavec a zvýrazní hledaná slova
async function jOdstavecPrepisu(li, index, dotaz){
  const tl = li.querySelector('.agenda-prepis-tl'), box = li.querySelector(':scope > .agenda-prepis');
  if (!tl || !box) return;
  if (box.hidden) await jPrepniPrepis(tl);
  const p = box.querySelectorAll('p:not(.agenda-prepis-pozn)')[index];
  if (!p) return;
  p.innerHTML = hZvyrazni(p.innerHTML, hSlova(dotaz, 2));
  setTimeout(() => p.scrollIntoView({behavior: 'smooth', block: 'center'}), 300);   // až se přepis rozbalí
}

// #bod-7 v adrese: bod programu se otevře a krátce zvýrazní
function jBodZHashe(){
  const mm = /^#bod-([^&]+)(?:&p=(\d+)(?:&q=(.*))?)?$/.exec(location.hash);
  if (!mm) return;
  const bod = decodeURIComponent(mm[1]);
  const li = [...document.querySelectorAll('#jednani-results .agenda-item')].find(x => x.dataset.bod === bod);
  if (!li) return;
  jSetAgendaItem(li, true);
  if (mm[2]) { jOdstavecPrepisu(li, Number(mm[2]), decodeURIComponent(mm[3] || '')); return; }
  jUkazBod(li);
  li.classList.add('agenda-item--flash');
  setTimeout(() => li.classList.remove('agenda-item--flash'), 2500);
}

// Načte data.json jednání a vykreslí stránku. `id` = RRRR-MM-DD-typ (název složky).
// délka jednání, zdroje a sdílení: na široké obrazovce v levém sloupci pod tématy, jinak (v kódu i na mobilu) až za kartou Program
function jRozmistiPodProgramem(){
  const blok = document.querySelector('.jd-pod-programem'), mq = window.matchMedia('(min-width:900px)');
  if (!blok) return;
  const umísti = () => {
    const cil = mq.matches ? document.querySelector('.jd-temata-blok') : document.querySelector('.jd-hlavni');
    if (cil && blok.parentElement !== cil) cil.appendChild(blok);
  };
  umísti();
  mq.addEventListener('change', umísti);
}
async function jednaniStranka(id){
  const box = document.getElementById('jednani-results');
  jDetailPripoj();
  try {
    const get = url => fetch(url).then(r => r.ok ? r.json() : null).catch(() => null);
    const [obal, people, aff, obdobi, parcely, parcelyStarsi, terminy] = await Promise.all([
      fetch(`/jednani/${id}/data.json`).then(r => {
        if (!r.ok) throw new Error('HTTP ' + r.status);
        return r.json();
      }),
      get('/lide/people.json'), get('/lide/affiliations.json'), get('/jednani/volebni-obdobi.json'),
      get('/jednani/parcely-odkazy.json'), get('/jednani/parcely-starsi.json'), get('/usneseni/terminy.json'),
      jLoadRefs()
    ]);
    if (people) {
      const lide = people.people || [];
      jSetPeople(lide);
      J_PEOPLE = new Map(lide.map(p => [p.id, p]));
    }
    if (aff) { J_AFF = aff.affiliations || []; jSetFunkce(J_AFF); }
    TERM_BOUNDARIES = (obdobi && obdobi.obdobi) || [];
    PARCEL_URLS = (parcely && parcely.parcely) || {};
    PARCEL_STARSI = (parcelyStarsi && parcelyStarsi.meetings) || {};
    J_TERMINY = (terminy && terminy.terminy) || {};
    const m = Object.assign({}, obal.meeting, {_id: obal.id});
    if (!m.id) m.id = obal.legacy_id;   // záznamy z usneseni.cz nemají vlastní id
    m._novinyClanek = obal.noviny_clanek || null;
    m._starsi = J_ZDROJE_STARSI.includes(obal.zdroj_dat);
    m._noviny = obal.zdroj_dat === 'noviny-jednani';
    m._arch = m._starsi && !m._noviny && (m.source || '').startsWith('archiv zápisů');
    const slug = jSlugForMeeting(m);
    if (obal.temata) { J_SHRNUTI[slug] = {temata: obal.temata, clanek: obal.clanek || ''}; m.ma_temata = true; }
    if (obal.prepis_zacatky) J_PREPISY[slug] = obal.prepis_zacatky;
    jPripravJednani(m, obal.zruseno || {}, obal.vybor_odkazy || {});
    JEDNANI_DB = {meetings: [m]};
    m._sousedi = obal.sousedi || {};
    box.innerHTML = jStrankaHtml(m);
    // odkazy na sousední jednání jsou už ve statickém HTML (build); jen když tam chybí, doplní se tady
    if (!document.querySelector('.jd-sousedi')) document.getElementById('j-split').insertAdjacentHTML('afterend', jSousediHtml(m._sousedi));
    jRozmistiPodProgramem();
    jNaplanujLepky();
    jBodZHashe();
    // #clanek v adrese (odkaz „Celý článek“ z /noviny/zastupitelstvo.html): článek je rovnou rozbalený
    if (location.hash === '#clanek') {
      jClanekNastav(true);
      history.replaceState(null, '', location.pathname + location.search);
      document.querySelector('.jd-clanek-karta')?.scrollIntoView({block: 'start'});
    }
    window.addEventListener('hashchange', jBodZHashe);
    document.addEventListener('click', e => {
      const a = e.target.closest('.jd-noviny-clanek');
      if (!a || e.ctrlKey || e.metaKey || e.shiftKey) return;
      e.preventDefault();
      jNovinyClanekOkno(a);
    });
    box.addEventListener('click', e => {
      if (!e.target.closest('.jd-clanek-toggle')) return;
      jClanekNastav(true);
      // s rozbaleným článkem je v kartě vedle vždy celý Program: otevřený bod se zavře
      const otevreny = box.querySelector('.jd-program .agenda-list > .agenda-item--expanded');
      if (otevreny) {
        jSetAgendaItem(otevreny, false);
        history.replaceState(null, '', jHashBodu(null));
      }
    });
  } catch (e) {
    box.innerHTML = '<p class="lede">Jednání se nepodařilo načíst (' + jEscapeHtml(e.message) + '). Zkuste stránku obnovit.</p>';
  } finally {
    document.getElementById('panel-jednani-strana')?.classList.add('jd-nacteno');   // až teď se ukážou odkazy na sousední jednání v toku stránky (viz CSS)
  }
}
