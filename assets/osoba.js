// ===== Samostatná stránka osoby (/lide/<id>.html) =====
// Šablona je content/osoba.html, stránky z ní generuje scripts/build.py
// (build_osoby). Vizitka se kreslí sdílenou pcDetailHtml z assets/helpers.js.

// U vazby „člen/předseda finančního|kontrolního výboru“ a člena komise RM
// (sportovní, kulturní, stavebně-dopravní, pracovní skupina pro oslavy) spočítá
// účast na zveřejněných zápisech v období vazby. Jména v zápisech jsou
// normalizovaná podle Lidí (viz jednani/README.md), párují se přes jNameKey.
// Výbory vedou v zápisech všechny členy; komise jen ty, které zápis jmenuje
// — kdo v zápisu není, se do počtu nezapočítá (viz jednani/README.md → komise.json).
const L_ATTENDANCE_ROLES = [
  {re: /finančního výboru/i, type: 'Finanční výbor', komise: false},
  {re: /kontrolního výboru/i, type: 'Kontrolní výbor', komise: false},
  {re: /Komise sportovní/i, type: 'Sportovní komise', komise: true},
  {re: /Sbor\w* pro občanské záležitosti/i, type: 'Sbor pro občanské záležitosti', komise: true},
  {re: /školské rady ZŠ Pečky/i, type: 'Školská rada', komise: true, org: 'zs-pecky'},
  {re: /Kulturní komise|Komise pro kulturu a vzdělávání/i, type: 'Kulturní komise', komise: true},
  {re: /Komise stavebně-dopravní|Komise pro životní prostředí/i, type: 'Stavebně-dopravní komise', komise: true},
  {re: /Pracovní skupin\w* pro oslavy/i, type: 'Pracovní skupina pro oslavy 100 let', komise: true}
];
function lAttachVyborAttendance(db, meetings){
  const people = db.people || db;
  (Array.isArray(people) ? people : []).forEach(p => {
    const key = jNameKey([p.first_name, p.last_name].filter(Boolean).join(' '));
    // _timeline drží kopie vazeb (pcBuildTimeline), ne tytéž objekty
    [...(p._affs || []), ...(p._timeline || [])].forEach(a => {
      const hit = L_ATTENDANCE_ROLES.find(r => r.re.test(a.role || ''));
      if (!hit || a.organization_id !== (hit.org || 'mesto-pecky')) return;
      const type = hit.type;
      const from = a.from ? String(a.from).padEnd(10, a.from.length === 4 ? '-01-01' : '') : '0000';
      const to = a.to ? String(a.to).padEnd(10, a.to.length === 4 ? '-12-31' : '') : '9999';
      const ms = meetings.filter(m => (m.bodies || [m.type]).includes(type) && m.date >= from && m.date <= to);
      if (!ms.length) return;
      let present = 0, excused = 0, other = 0, unknown = 0, skipped = 0;
      ms.forEach(m => {
        const at = m.attendance || {};
        if (at.present == null) { unknown++; return; }
        if ((at.present_names || []).some(n => jNameKey(n) === key)) { present++; return; }
        const ab = (at.absent_names || []).find(x => jNameKey(x.name) === key);
        // zápisy ve vybory.json vždy vedou všechny členy (přítomné i chybějící);
        // kdo není zmíněný vůbec, tehdy ve výboru nebyl — typicky vazba
        // s rokem místo přesného data („2019“), jednání se nezapočítá
        if (!ab) { skipped++; return; }
        if (/^omluven/.test(ab.note || '')) excused++;
        else other++;
      });
      const known = ms.length - unknown - skipped;
      if (hit.komise && known + unknown === 0) return;
      const hash = hit.komise ? 'komise' : type === 'Finanční výbor' ? 'financni-vybor' : 'kontrolni-vybor';
      const parts = [`${pcGendered(p, 'přítomen', 'přítomna')} na ${present} z ${known}`];
      if (excused) parts.push(`${pcGendered(p, 'omluven', 'omluvena')} ${excused}×`);
      if (other) parts.push(`jinak ${pcGendered(p, 'nepřítomen', 'nepřítomna')} ${other}×`);
      a._extraHtml = `<p class="tl-note">Zveřejněná jednání ${hit.komise ? 'komise' : 'výboru'} v tomto období${hit.komise ? ' (jen ta, kde je zápis jmenuje)' : ''}: ${jEscapeHtml(parts.join(', '))}` +
        (unknown ? ` (u ${unknown} zápis účast neuvádí)` : '') +
        ` · <a href="/jednani/#${hash}">zápisy v sekci Jednání</a></p>`;
    });
  });
}

// Docházka na jednáních Rady a Zastupitelstva (jednani/absence.json, počítá ji
// jednani/scripts/absence.py). Vazba radní/starosta/místostarosta → blok „Rada“,
// vazba zastupitel → blok „Zastupitelstvo“ ve volebním období, které se s vazbou
// překrývá. Bloky 2018–2022 pokrývají jen zveřejněné zápisy (blok.od).
const L_OBDOBI_HRANICE = {'2018': ['2018-11-14', '2022-10-20'], '2022': ['2022-10-20', '2026-11-04'], '2026': ['2026-11-04', '9999-12-31']};
function lAttachJednaniAttendance(db, absence){
  const people = db.people || db;
  const isoDen = (d, konec) => !d ? (konec ? '9999-12-31' : '0000-01-01')
    : (/^\d{4}$/.test(d) ? d + (konec ? '-12-31' : '-01-01') : String(d));
  const datumCz = iso => { const [y, m, d] = iso.split('-'); return `${+d}. ${+m}. ${y}`; };
  (Array.isArray(people) ? people : []).forEach(p => {
    const key = jNameKey([p.first_name, p.last_name].filter(Boolean).join(' '));
    [...(p._affs || []), ...(p._timeline || [])].forEach(a => {
      if (a.organization_id !== 'mesto-pecky') return;
      const organ = a.role_type === 'zastupitel' ? 'Zastupitelstvo'
        : ['rada', 'starosta', 'mistostarosta'].includes(a.role_type) ? 'Rada' : '';
      if (!organ) return;
      const from = isoDen(a.from, false), to = isoDen(a.to, true);
      const lines = [];
      (absence.obdobi || []).filter(b => b.organ === organ).forEach(b => {
        const h = L_OBDOBI_HRANICE[String(b.obdobi).slice(0, 4)];
        if (!h || !(from < h[1] && to > h[0])) return;
        const r = (b.radky || []).find(x => jNameKey(x.jmeno) === key);
        if (!r || !r.mandat) return;
        const pritomen = r.mandat - r.nebyl;
        const parts = [`${pcGendered(p, 'přítomen', 'přítomna')} na ${pritomen} z ${r.mandat} jednání (${Math.round(100 - r.podil)} %)`];
        if (r.omluven) parts.push(`${pcGendered(p, 'omluven', 'omluvena')} při zahájení ${r.omluven}×`);
        if (r.nepritomen) parts.push(`bez omluvy ${r.nepritomen}×`);
        if (r.dorazil) parts.push(`${pcGendered(p, 'dorazil', 'dorazila')} později ${r.dorazil}×`);
        lines.push(`Zveřejněná jednání ${organ === 'Rada' ? 'Rady města' : 'Zastupitelstva'} ${jEscapeHtml(b.obdobi)} (od ${datumCz(r.mandat_od || b.od)}): ${jEscapeHtml(parts.join(', '))}`);
      });
      if (!lines.length) return;
      a._extraHtml = (a._extraHtml || '') + lines.map(l => `<p class="tl-note">${l} · <a href="/jednani/absence.html">tabulka docházky</a></p>`).join('');
    });
  });
}

// aktuální funkce osoby od nejvýznamnější (řádek pod jménem)
function osobaAktualniRole(p){
  const seen = new Set();
  return (p._timeline || []).filter(pcActive)
    .sort((a, b) => pcTlRank(a.role_type) - pcTlRank(b.role_type))
    .map(a => pcRoleLabel(a.role))
    .filter(r => r && !seen.has(r) && seen.add(r))
    .join(', ');
}

async function osobaStranka(id){
  const host = document.getElementById('osoba-detail');
  const json = async url => {
    const r = await fetch(url);
    if (!r.ok) throw new Error(url + ': HTTP ' + r.status);
    return r.json();
  };
  try {
    const [peopleDoc, orgsDoc, affsDoc] = await Promise.all(
      ['people', 'organizations', 'affiliations'].map(f => json(jWithBase('/lide/' + f + '.json'))));
    await pcLoadSources(); // číselník zdrojů (sources.json), viz SPEC §3.8
    const p = (peopleDoc.people || []).find(x => x.id === id);
    if (!p) throw new Error('osoba ' + id + ' v datech není');

    const orgById = {};
    (orgsDoc.organizations || []).forEach(o => { orgById[o.id] = o; });
    const affs = affsDoc.affiliations || [];
    p._affs = affs.filter(a => a.person_id === id).map(a => Object.assign(a, {_org: orgById[a.organization_id] || null}));
    p._timeline = pcBuildTimeline(id, affs, orgById);

    // účast na jednáních je nepovinná — bez souborů se detail vykreslí bez ní
    try {
      const docs = await Promise.all(['vybory', 'komise', 'skolska-rada'].map(f =>
        json(jWithBase('/jednani/' + f + '.json')).catch(() => ({}))));
      const zapisy = docs.flatMap(d => d.meetings || []);
      if (zapisy.length) lAttachVyborAttendance([p], zapisy);
    } catch (e) { console.warn('Lidé: účast na výborech —', e); }
    try {
      lAttachJednaniAttendance([p], await json(jWithBase('/jednani/absence.json')));
    } catch (e) { console.warn('Lidé: docházka —', e); }

    const mandate = p._affs.find(a => a.role_type === 'zastupitel' && a.current);
    const partyId = pcPartyIdAt(affs, id, mandate ? mandate.from : '9999-12-31');
    const party = partyId ? orgById[partyId] : null;
    const ring = party && party.color ? `var(--org-${party.id}, ${party.color})` : null;

    host.innerHTML = pcDetailHtml(p, {
      page: true,
      subtitle: osobaAktualniRole(p),
      avatar: pcAvatarHtml(p, {size: 96, ring: ring}),
      orgHrefPrefix: jWithBase('/lide/')
    });
  } catch (e) {
    const status = host.querySelector('.search-status');
    if (status) status.remove();
    host.insertAdjacentHTML('beforeend',
      '<div class="callout"><strong>Vizitku se nepodařilo načíst.</strong> ' + jEscapeHtml(e.message || '') +
      ' · <a href="' + jWithBase('/lide/') + '">Všichni lidé</a></div>');
    console.warn('Lidé: načtení osoby selhalo —', e);
  }
}
