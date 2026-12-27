// Vyhledávání v indexu peckybot/index.json (generuje scripts/build_peckybot_index.py).
// tokenize() MUSÍ dávat stejné tokeny jako tokenize() v tom skriptu (proto se nemění);
// zlepšení probíhají v době dotazu: synonyma, prefixová shoda, boosty záměru, diverzita.

import { SYNONYM_GROUPS } from "./synonyms.ts";

export interface Index {
  v: number;
  h?: string; // otisk obsahu, přidává se k URL dávek textů (cache)
  shard: number;
  chunks: { u: string; t: string }[];
  post: Record<string, number[]>; // token -> [idx, tf, idx, tf, ...]
}

/** Který rejstřík úryvek pochází z: hlavní (peckybot/index.json) nebo archiv (peckybot/archiv/index.json). */
export type Src = "main" | "archiv";

export interface Hit {
  id: number; // lokální v rejstříku `src`
  score: number;
  src?: Src; // doplňuje searchAll(); bez něj je to hlavní rejstřík
}

const STEM_LEN = 6;
const STOPWORDS = new Set([
  "aby", "ale", "ani", "jak", "jako", "jsou", "jeho", "jejich", "kde", "kdy",
  "kteri", "ktery", "ktera", "ktere", "nebo", "pri", "pro", "proc", "tak",
  "ten", "the", "toho", "tom", "tato", "tyto", "byl", "byla", "bylo", "byt",
  "bude", "jsem", "jste", "jsme", "mesto", "mesta", "mestem", "pecky", "pecek",
  "peckach", "cislo", "cisl", "dle", "ode", "napr", "tzn", "atd",
  "kolik", "jaky", "jaka", "jake", "jaci", "maji", "nejaky", "nejaka", "nejake", "pripadne",
]);

export function tokenize(text: string): string[] {
  const s = text.toLowerCase().normalize("NFD").replace(/\p{M}/gu, "");
  const out: string[] = [];
  for (const w of s.match(/[a-z0-9]+/g) ?? []) {
    if (w.length < 3 || STOPWORDS.has(w)) continue;
    out.push(w.slice(0, STEM_LEN));
  }
  return out;
}

function fold(text: string): string {
  return text.toLowerCase().normalize("NFD").replace(/\p{M}/gu, "");
}

// ---- synonyma ----
const SYN_WEIGHT = 0.5;
const SYN_BUDGET = 0.8; // max. součet vah synonym jednoho tokenu
const PREFIX_WEIGHT = 0.4;
const INTERROGATIVES = new Set(["kdo", "kdy", "jak", "proc", "kde", "jaky", "kolik"]);
const INTERROGATIVE_WEIGHT = 0.3; // „kdo“ v nadpisech nemá přebít obsahové slovo
const TITLE_MATCH_BOOST = 1.1; // název úryvku obsahuje alespoň dvě obsahová slova dotazu
const TITLE_MATCH_TOP = 80; // kolik nejlepších úryvků se kontroluje (CPU)
const MONTH_STEMS = ["leden", "unor", "brezen", "duben", "kveten", "cerven", "cerven", "srpen", "zari", "rijen", "listop", "prosin"];
const CONTEXT_WEIGHT = 0.5; // váha tokenů z předchozí otázky

let synMap: Map<string, string[]> | null = null;
function synonymsOf(tok: string): string[] {
  if (!synMap) {
    synMap = new Map();
    for (const group of SYNONYM_GROUPS) {
      const stems = [...new Set(group.flatMap(tokenize))];
      for (const s of stems) {
        const cur = synMap.get(s) ?? [];
        for (const o of stems) if (o !== s && !cur.includes(o)) cur.push(o);
        synMap.set(s, cur);
      }
    }
  }
  return synMap.get(tok) ?? [];
}

// ---- prefixová shoda (jen pro tokeny bez přesné shody) ----
const prefixCache = new WeakMap<Index, Map<string, string[]>>();
function prefixMap(index: Index): Map<string, string[]> {
  let m = prefixCache.get(index);
  if (!m) {
    m = new Map();
    for (const key of Object.keys(index.post)) {
      for (const len of [4, 5]) {
        if (key.length > len) {
          const p = key.slice(0, len);
          const arr = m.get(p);
          if (arr) arr.push(key);
          else m.set(p, [key]);
        }
      }
    }
    prefixCache.set(index, m);
  }
  return m;
}

function fuzzyKeys(index: Index, tok: string): string[] {
  const m = prefixMap(index);
  const tries = tok.length >= STEM_LEN ? [tok.slice(0, 5), tok.slice(0, 4)] : tok.length <= 5 && tok.length >= 4 ? [tok] : [];
  for (const p of tries) {
    const keys = m.get(p);
    if (keys && keys.length) {
      // nejčastější klíče (největší posting) jako nejpravděpodobnější tvar, max 4
      return keys.slice().sort((a, b) => index.post[b].length - index.post[a].length).slice(0, 4);
    }
  }
  return [];
}

// ---- záměr dotazu ----
const PEOPLE_BOOST = 1.8;
const WHO_BOOST = 1.4;
const ROLE_BOOST = 1.2; // obecné slovo role bez „kdo je“ (starosta, zastupitel…)
const ORG_BOOST = 1.7;
const NUMBER_BOOST = 1.6;
const SUMMARY_BOOST = 1.3;
const WEB_NUMBER_BOOST = 1.0; // ostatní “Web —” úryvky beze změny (zvýšení na 1.2+ zhoršilo eval)
const ROSTER_BOOST = 2.2;
const JEDNANI_PENALTY = 0.75; // jednání při dotazu na osobu/složení
const PAKT_PENALTY = 0.5;
const QUESTION_PENALTY = 0.65;
const CALENDAR_BOOST = 1.5;
const CAL_DATE_BOOST = 2.2;
const CAL_FUTURE_BOOST = 1.25;
const REF_BOOST = 2;
const DATE_BOOST = 3;

const CONTACT_RE = /\b(telefon\w*|mobil\w*|e-?mail\w*|kontakt\w*)/;
const WHO_RE = /\bkdo (je|jsou|byl|byla|byli)\b/;
const ROLE_RE = /\b(starost\w*|mistostarost\w*|zastupitel\w*|radni\w*|clen\w*|reditel\w*|predsed\w*)\b/;
const ORG_RE = /\b(knihovn\w*|skol[aeuy]|skolk\w*|restaurac\w*|spolek|spolk\w*|klub\w*|najist|najez\w*|hospod\w*|hospud\w*|kavarn\w*|hasic\w*|sokol\w*|organizac\w*|obed\w*|jidelna|jidelny)\b/;
const NUMBER_RE = /\b(kolik|stoji|stal\w*|plati\w*|poplat\w*|cena|cen[auy]|castk\w*|rozpocet|rozpoct\w*|dluh\w*|uver\w*|dotac\w*|naklad\w*|mil[ie]on\w*)\b/;
const ROSTER_RE = /\b(slozeni|starostov\w*|kolik je (zastupitel\w*|clenu|radnich)|kdo (sedi|zasedal\w*|je|jsou|byl\w*|zastupuje).*\b(rad[eayuě]|rade|zastupitelstv\w*|vybor\w*|komis\w*)|kdo byl\w* .*starost\w*|(clen\w*|sloz\w*).*\b(rad[ay]|vybor\w*|komis\w*|zastupitelstv\w*))/;
const CALENDAR_RE = /\b(kdy|akce|akci|akcich|dnes|zitra|pozitri|vikend\w*|tyden|tydne|koncert\w*|kalendar\w*|plakat\w*|program|sobot\w*|nedel\w*)\b/;

export interface Intent {
  contact: boolean;
  who: boolean;
  role: boolean;
  org: boolean;
  number: boolean;
  roster: boolean;
  general: boolean; // „co se děje / co nového“
  rent: boolean; // pronájem
  latest: 'RM' | 'ZM' | 'any' | null; // „poslední rada/zastupitelstvo/jednání“
  summary: boolean;
  historyWords: boolean; // vývoj, historie, dříve…
  status: boolean; // dotaz na aktuální stav
  pub: boolean; // pivo, hospoda, kde se najíst
  history: boolean; // minulost: roky, „byl“, „po revoluci“, „dříve“
  calendar: boolean;
  namesPerson: boolean; // v dotazu je slovo s velkým písmenem mimo začátek (jméno)
  electionYear: string | null; // „volby 2026“ -> "2026"
  refs: string[]; // např. "RM 5/2026"
  dates: string[]; // ISO RRRR-MM-DD (z dotazu)
  calDates: string[]; // ISO data odvozená z „dnes/zítra/víkend/týden“
}

function iso(d: Date): string {
  return `${d.getUTCFullYear()}-${String(d.getUTCMonth() + 1).padStart(2, "0")}-${String(d.getUTCDate()).padStart(2, "0")}`;
}

// today = ISO datum (RRRR-MM-DD); relativní výrazy se počítají vůči němu
export function relativeDates(q: string, today: string): string[] {
  const t0 = new Date(today + "T00:00:00Z");
  if (isNaN(t0.getTime())) return [];
  const day = (n: number) => iso(new Date(t0.getTime() + n * 86400000));
  const dow = (t0.getUTCDay() + 6) % 7; // po=0 … ne=6
  const out: string[] = [];
  const range = (from: number, to: number) => { for (let i = from; i <= to; i++) out.push(day(i)); };
  if (/\bdnes\w*/.test(q)) out.push(day(0));
  if (/\bzitra\b/.test(q)) out.push(day(1));
  if (/\bpozitri\b/.test(q)) out.push(day(2));
  if (/\bvikend\w*/.test(q)) {
    const nextWeek = /\b(pristi|dalsi)\b/.test(q);
    const sat = nextWeek ? 12 - dow : 5 - dow;
    out.push(day(sat), day(sat + 1));
  }
  if (/\b(tento|tenhle|ten|tohoto) tyden\b|\btydne\b/.test(q) && !/\bpristi\b/.test(q)) range(0, 6 - dow);
  if (/\bpristi (tyden|tydne)\b/.test(q)) range(7 - dow, 13 - dow);
  return [...new Set(out)];
}

export function detectIntent(query: string, today?: string): Intent {
  const q = fold(query);
  const refs: string[] = [];
  const dates: string[] = [];
  for (const m of q.matchAll(/\b(rm|zm|rada|rady|zastupitelstv\w*)\s*(?:c\.?\s*)?(\d{1,3})\s*\/\s*(\d{4})\b/g)) {
    const kind = m[1] === "zm" || m[1].startsWith("zastup") ? "ZM" : "RM";
    refs.push(`${kind} ${Number(m[2])}/${m[3]}`);
  }
  for (const m of q.matchAll(/\bu([rz])\s*-\s*\d+\s*-\s*(\d{1,3})\s*\/\s*(\d{2})\b/g)) {
    refs.push(`${m[1] === "z" ? "ZM" : "RM"} ${Number(m[2])}/20${m[3]}`);
  }
  for (const m of q.matchAll(/\b(\d{1,2})\s*\.\s*(\d{1,2})\s*\.\s*(\d{4})\b/g)) {
    const [d, mo] = [Number(m[1]), Number(m[2])];
    if (d >= 1 && d <= 31 && mo >= 1 && mo <= 12) {
      dates.push(`${m[3]}-${String(mo).padStart(2, "0")}-${String(d).padStart(2, "0")}`);
    }
  }
  const MONTHS: [string, number][] = [["ledn", 1], ["unor", 2], ["brez", 3], ["dub", 4], ["kvet", 5], ["cervenc", 7], ["cerv", 6], ["srp", 8], ["zari", 9], ["rij", 10], ["listop", 11], ["prosin", 12]];
  for (const m of q.matchAll(/\b(\d{1,2})\s*\.?\s*([a-z]{3,})\s+(\d{4})\b/g)) {
    const mo = MONTHS.find(([p]) => m[2].startsWith(p));
    const d = Number(m[1]);
    if (mo && d >= 1 && d <= 31) dates.push(`${m[3]}-${String(mo[1]).padStart(2, "0")}-${String(d).padStart(2, "0")}`);
  }
  const words = query.split(/\s+/).slice(1);
  return {
    contact: CONTACT_RE.test(q),
    who: WHO_RE.test(q),
    role: ROLE_RE.test(q),
    org: ORG_RE.test(q),
    number: NUMBER_RE.test(q),
    roster: ROSTER_RE.test(q),
    general: /\bco se deje\b|\bco (je )?noveho\b|\bco nove\b|\bdeje se\b/.test(q),
    rent: /\b(pronaj\w*|k pronajmu)\b/.test(q),
    latest: /\b(posledn\w*|nejnovejs\w*|aktualn\w*|naposledy)\b/.test(q)
      ? /\b(zastupitelstv\w*|zm)\b/.test(q) ? "ZM" : /\b(rad[aeuyě]|rade|radou|rm)\b/.test(q) ? "RM" : /\b(zasedani|jednani)\b/.test(q) ? "any" : null
      : null,
    summary: /\b(shrnut\w*|souhrn\w*|strucn\w*|o cem (se )?jednal\w*|co se (resil\w*|probiral\w*|schval\w*))\b/.test(q),
    historyWords: /\b(histori\w*|vyvoj\w*|drive|drivejsi|minul\w*|men[ie]l\w*|loni|pred \d+)\b/.test(q),
    status: /\b(hotov\w*|dokonc\w*|aktualn\w*|nyni|soucasn\w*|stav|uz je|jak to vypada|jak pokrac\w*)\b/.test(q),
    pub: /\b(pivo|piva|pivko|hospod\w*|hospud\w*|najist|najez\w*|restaurac\w*|kavarn\w*)\b/.test(q),
    history: /\b(byl\w*|\d{4}|revoluc\w*|drive|historie|minul\w*|davn\w*|predchozi)\b/.test(q),
    calendar: CALENDAR_RE.test(q),
    electionYear: /\bvolb\w*|\bvolebn\w*/.test(q) ? (q.match(/\b20(14|18|22|26)\b/)?.[0] ?? null) : null,
    namesPerson: words.some((w) => /^\p{Lu}\p{Ll}{2,}/u.test(w)),
    refs,
    dates,
    calDates: today ? relativeDates(q, today) : [],
  };
}

export interface SearchOptions {
  context?: string; // předchozí otázka (nižší váha)
  perUrlCap?: number; // max. úryvků ze stejného odkazu, pokud skóre není dominantní
  today?: string; // RRRR-MM-DD (Praha); pro „dnes/zítra/víkend/tento týden“
}

const DEFAULT_CAP = 4;
const DOMINANT = 0.8; // úryvek se skóre >= 80 % nejlepšího se do limitu nepočítá

const MEETING_DATE_RE = /^\/jednani\/(\d{4})-(\d{2})-(\d{2})-/; // /jednani/RRRR-MM-DD-typ/
const RECENCY_MAX = 1.35; // jen když v čele výsledků jsou samá jednání
const RECENCY_STATUS = 1.3; // dotaz na stav („už je hotový“, „aktuálně“) // nejnovější jednání ×1.3, po 4 letech ×1
const RECENCY_DAYS = 540;
const LATEST_BOOST = 2;
const SUMMARY_TITLE_BOOST = 1.6;
const HISTORY_PENALTY = 0.55; // „historie…“ při dotazu na aktuální cenu
const RENT_BOOST = 1.5;
const RENT_RECENT_BOOST = 1.5; // čerstvá jednání o pronájmu (záměr, nájemní smlouva)
const PUB_BOOST = 2;
const ELECTION_BOOST = 1.6;

function daysAgo(u: string, today: string): number | null {
  const m = u.match(MEETING_DATE_RE);
  if (!m) return null;
  return (Date.parse(today + "T00:00:00Z") - Date.parse(`${m[1]}-${m[2]}-${m[3]}T00:00:00Z`)) / 86400000;
}

function chunkBoost(c: { u: string; t: string }, it: Intent, today?: string, qtoks?: Set<string>): number {
  let f = 1;
  const summ = /^Shrnutí jednání — (Rada|Zastupitelstvo)/.test(c.t);
  const meeting = c.t.startsWith("RM ") || c.t.startsWith("ZM ") || summ;
  const mtype = summ ? (c.t.includes("— Rada") ? "RM" : "ZM") : c.t.slice(0, 2);
  if (it.summary && summ) f *= SUMMARY_TITLE_BOOST;
  if (meeting && today) {
    const age = daysAgo(c.u, today);
    if (age !== null && age >= -14) {
      if (it.status) f *= 1 + (RECENCY_STATUS - 1) * Math.max(0, 1 - age / RECENCY_DAYS);
      if (it.latest && (it.latest === "any" || mtype === it.latest)) {
        if (age <= 90) f *= 1 + (LATEST_BOOST - 1) * (1 - age / 90) ** 2 * 3; // nejnovější nejvíc
        if (summ ? it.summary : !it.summary && /přehled jednání/.test(c.t)) f *= 1.5;
      }
    }
  }
  if (it.number && /historie/i.test(c.t) && !it.historyWords) f *= HISTORY_PENALTY;
  if (it.rent && c.t.startsWith("Web — Prostory")) f *= RENT_BOOST;
  if (it.rent && meeting && today && /pronáj|nájem|nájm|záměr/i.test(c.t)) {
    const age = daysAgo(c.u, today);
    if (age !== null && age >= -14 && age <= 150) f *= RENT_RECENT_BOOST;
  }
  // „volby 2026“: stránka těch voleb má přednost před profily uskupení
  if (it.electionYear && c.t.startsWith(`Web — Volby ${it.electionYear}`)) f *= ELECTION_BOOST;
  if (it.pub && /^Organizace — Restaurace/.test(c.t)) f *= PUB_BOOST;
  const isPerson = c.t.startsWith("Lidé —");
  const isMeeting = c.t.startsWith("RM ") || c.t.startsWith("ZM ");
  const personIntent = it.who || it.roster || (it.contact && (it.role || it.namesPerson));
  if (isPerson) {
    if (it.contact && !it.org && (it.role || it.who || it.namesPerson)) f *= PEOPLE_BOOST;
    else if (it.who) f *= WHO_BOOST;
    else if (it.role && !it.org) f *= ROLE_BOOST;
  }
  if (it.org && c.t.startsWith("Organizace —")) f *= ORG_BOOST;
  if (it.number && c.t.startsWith("Web —")) f *= /shrnut/i.test(c.t) ? NUMBER_BOOST * SUMMARY_BOOST : WEB_NUMBER_BOOST;
  if (it.roster && /Složení|Starostové/.test(c.t)) f *= ROSTER_BOOST;
  else if (/^Starostové/.test(c.t) && !it.history && (it.who || it.role)) f *= 0.5; // přítomný čas: nejdřív aktuální osoba
  else if (/^Složení/.test(c.t) && !it.roster && it.who && it.role) f *= 0.7;
  if (isPerson && it.who && it.role && !it.history && !it.org) f *= PEOPLE_BOOST / WHO_BOOST;
  if (c.t.startsWith("Kalendář") && it.number && !it.calendar) f *= 0.6;
  if (personIntent && isMeeting) f *= JEDNANI_PENALTY;
  if (personIntent && /Pakt/.test(c.t)) f *= PAKT_PENALTY;
  if (c.t.startsWith("Web —") && c.t.endsWith("?")) {
    // výjimka: dotaz se s nadpisem shoduje alespoň ve dvou obsahových slovech
    let common = 0;
    if (qtoks) for (const t of new Set(tokenize(c.t.replace(/^Web — /, "")))) if (qtoks.has(t)) common++;
    if (common < 2) f *= QUESTION_PENALTY;
  } // nadpisy-otázky vyhrávají na obecná slova
  if (c.t.startsWith("Kalendář")) {
    if (it.calendar) f *= CALENDAR_BOOST;
    const m = c.t.match(/\((\d{1,2})\. (\d{1,2})\. (\d{4})\)\s*$/);
    if (m) {
      const d = `${m[3]}-${m[2].padStart(2, "0")}-${m[1].padStart(2, "0")}`;
      if (it.calDates.includes(d) || it.dates.includes(d)) f *= CAL_DATE_BOOST;
      else if (it.calendar && today && d >= today) f *= CAL_FUTURE_BOOST;
    }
  }
  if (it.refs.some((r) => c.t.startsWith(r + " "))) f *= REF_BOOST;
  if (it.dates.some((d) => c.u.includes(d))) f *= DATE_BOOST;
  return f;
}

function addTerm(w: Map<string, number>, tok: string, weight: number) {
  if ((w.get(tok) ?? 0) < weight) w.set(tok, weight);
}

const weakResults = new WeakSet<Hit[]>();

/** Výsledek bez dostatečné shody s dotazem (nesmysl, náhodné slovo): odpověď má říct „nic relevantního“. */
export function isWeak(hits: Hit[]): boolean {
  return hits.length === 0 || weakResults.has(hits);
}

const MIN_COVERED = 2; // dotaz o 2+ slovech: alespoň jeden úryvek musí obsahovat aspoň dvě z nich

function isWeakMatch(index: Index, hits: Hit[], qset: Set<string>, covered: Map<number, number>, it: Intent): boolean {
  if (it.contact || it.who || it.role || it.org || it.roster || it.general || it.rent || it.latest || it.pub ||
      it.calendar || it.refs.length || it.dates.length || it.calDates.length) return false;
  if (qset.size === 0) return true;
  if (qset.size >= 2) {
    let best = 0;
    for (const h of hits) best = Math.max(best, covered.get(h.id) ?? 0);
    return best < MIN_COVERED;
  }
  // jedno slovo: některý z prvních úryvků ho musí mít v názvu
  const [tok] = [...qset];
  const forms = [tok, ...synonymsOf(tok)];
  return !hits.slice(0, 1).some((h) => tokenize(index.chunks[h.id].t).some((t) => forms.includes(t)));
}

export function search(index: Index, query: string, k: number, opts: SearchOptions = {}): Hit[] {
  const n = index.chunks.length;
  const weights = new Map<string, number>();
  const intent = detectIntent(query, opts.today);
  const qset = new Set(tokenize(query));
  for (const t of qset) addTerm(weights, t, (t === "kdo" ? intent.who && intent.role : INTERROGATIVES.has(t)) ? INTERROGATIVE_WEIGHT : 1);
  if (qset.has("noviny") || qset.has("novin")) {
    // „12/2018“ -> název čísla „Prosinec 2018“
    const m = fold(query).match(/\b(\d{1,2})\s*\/\s*(\d{4})\b/);
    if (m && +m[1] >= 1 && +m[1] <= 12) addTerm(weights, MONTH_STEMS[+m[1] - 1], 2);
  }
  if (intent.rent) {
    for (const t of ["mista", "misto", "mistu"]) weights.delete(t); // „místa“ nemá chytat garážová stání
    addTerm(weights, "prosto", 1);
  }
  if (intent.latest) {
    for (const t of ["posled", "nejnov", "aktual", "naposl"]) weights.delete(t);
    for (const [t] of [...weights]) if (/^(posled|nejnov)/.test(t)) weights.delete(t);
    addTerm(weights, "prehle", 1);
    addTerm(weights, "jednan", 0.8);
  }
  if (intent.general) {
    addTerm(weights, "kalend", 1);
    addTerm(weights, "akce", 0.8);
  }
  if (opts.context) for (const t of tokenize(opts.context)) addTerm(weights, t, CONTEXT_WEIGHT);
  for (const [t, w] of [...weights]) {
    const syns = synonymsOf(t);
    // celkový příspěvek synonym jednoho tokenu je omezen, ať nepřebije původní slovo
    const sw = Math.min(SYN_WEIGHT, SYN_BUDGET / Math.max(1, syns.length));
    for (const s of syns) addTerm(weights, s, w * sw);
  }
  for (const [t, w] of [...weights]) {
    if (index.post[t]) continue;
    for (const key of fuzzyKeys(index, t)) addTerm(weights, key, w * PREFIX_WEIGHT);
  }

  const scores = new Map<number, number>();
  const covered = new Map<number, number>(); // id -> počet různých slov z dotazu, která úryvek obsahuje
  for (const [tok, w] of weights) {
    const list = index.post[tok];
    if (!list) continue;
    const idf = Math.log(1 + n / (list.length / 2));
    const orig = qset.has(tok);
    for (let i = 0; i < list.length; i += 2) {
      const id = list[i];
      if (orig) covered.set(id, (covered.get(id) ?? 0) + 1);
      scores.set(id, (scores.get(id) ?? 0) + w * (1 + Math.log(list[i + 1])) * idf);
    }
  }
  if (scores.size === 0) return [];

  const boosted = [...scores.entries()].map(([id, score]) => ({
    id,
    score: score * chunkBoost(index.chunks[id], intent, opts.today, qset),
  }));
  boosted.sort((a, b) => b.score - a.score || b.id - a.id); // při shodě novější úryvek
  const content = [...qset].filter((t) => !INTERROGATIVES.has(t));
  if (content.length >= 2) {
    for (const h of boosted.slice(0, TITLE_MATCH_TOP)) {
      const tt = new Set(tokenize(index.chunks[h.id].t));
      let c = 0;
      for (const t of content) if (tt.has(t)) c++;
      if (c >= 2) h.score *= TITLE_MATCH_BOOST;
    }
    boosted.sort((a, b) => b.score - a.score || b.id - a.id);
  }
  const isMeet = (id: number) => /^(RM|ZM) /.test(index.chunks[id].t);
  if (opts.today && boosted.length >= 3 && boosted.slice(0, 3).every((h) => isMeet(h.id))) {
    // v čele jsou jen jednání: novější jednání mírně dopředu (stejný text, různé roky)
    for (const h of boosted) {
      const age = isMeet(h.id) ? daysAgo(index.chunks[h.id].u, opts.today) : null;
      if (age !== null && age >= -14) h.score *= 1 + (RECENCY_MAX - 1) * Math.max(0, 1 - age / RECENCY_DAYS);
    }
    boosted.sort((a, b) => b.score - a.score || b.id - a.id);
  }

  const cap = opts.perUrlCap ?? DEFAULT_CAP;
  const top = boosted[0].score;
  const out: Hit[] = [];
  const overflow: Hit[] = [];
  const perUrl = new Map<string, number>();
  for (const h of boosted) {
    if (out.length >= k) break;
    const c = index.chunks[h.id];
    // omezení platí jen pro jednání a stránky „Web“; osoby, organizace, akce mají jeden společný odkaz
    const u = c.u.startsWith("/jednani/") || c.t.startsWith("Web —") ? c.u : c.t;
    const cnt = perUrl.get(u) ?? 0;
    if (cnt >= cap && h.score < DOMINANT * top) overflow.push(h);
    else {
      out.push(h);
      perUrl.set(u, cnt + 1);
    }
  }
  for (const h of overflow) if (out.length < k) out.push(h); // nikdy nezahazovat výsledky
  if (isWeakMatch(index, out, qset, covered, intent)) weakResults.add(out);
  return out;
}

// ---- archiv (starší jednání z úřední desky 2013 – duben 2021) ----
// Archivní rejstřík se načítá líně: jen když na něj dotaz míří, nebo hlavní rejstřík nestačí.

export const ARCHIV_FACTOR = 0.85; // archivní skóre ×0.85, ať při shodě vyhraje novější úryvek
export const ARCHIV_LOW_SCORE = 4; // nejlepší skóre z hlavního rejstříku pod touto hodnotou = slabá shoda (dobré dotazy na složení mají ≥ 5)

const ARCHIV_YEAR_RE = /\b(201\d|2020|2021)\b/;
const ARCHIV_WORDS_RE = /\b(drive|drivejsi|historie|historii|historick\w*|pred lety|archiv\w*|tehdy|v minulosti|starsi|starsich)\b/;

/** Míří dotaz na minulost před rokem 2022 (rok 2013–2021, datum, „dříve“, „historie“, „archiv“…)? */
export function wantsArchive(query: string): boolean {
  const q = fold(query);
  return ARCHIV_YEAR_RE.test(q) || ARCHIV_WORDS_RE.test(q);
}

export interface SearchAllOptions extends SearchOptions {
  archiv?: "auto" | "only"; // only = hledat jen v archivu (nástroj hledej_text, typ „archiv“)
}

/** Sloučení výsledků: archivní skóre × ARCHIV_FACTOR, při shodě vyhraje hlavní rejstřík; nejvýš k výsledků. */
export function mergeHits(main: Hit[], archiv: Hit[], k: number): Hit[] {
  const all: Hit[] = [
    ...main.map((h) => ({ ...h, src: "main" as Src })),
    ...archiv.map((h) => ({ id: h.id, score: h.score * ARCHIV_FACTOR, src: "archiv" as Src })),
  ];
  all.sort((a, b) => b.score - a.score || (a.src === b.src ? b.id - a.id : a.src === "main" ? -1 : 1));
  return all.slice(0, k);
}

/**
 * Hledání v hlavním rejstříku + (líně) v archivu. `getArchiv` se volá jen tehdy, když
 * (a) dotaz míří do minulosti (wantsArchive), nebo (b) hlavní výsledky jsou slabé (isWeak)
 * či s nízkým nejlepším skóre. Eval i Worker používají tuto funkci.
 */
export async function searchAll(
  main: Index,
  getArchiv: () => Promise<Index>,
  query: string,
  k: number,
  opts: SearchAllOptions = {},
): Promise<Hit[]> {
  const { archiv: mode, ...so } = opts;
  if (mode === "only") {
    const a = search(await getArchiv(), query, k, so);
    const out = a.map((h) => ({ ...h, src: "archiv" as Src }));
    if (isWeak(a)) weakResults.add(out);
    return out;
  }
  const m = search(main, query, k, so);
  const mainWeak = isWeak(m);
  const trigger = wantsArchive(query) || mainWeak || m[0].score < ARCHIV_LOW_SCORE;
  if (!trigger) return m.map((h) => ({ ...h, src: "main" as Src }));
  const a = search(await getArchiv(), query, k, so);
  const archWeak = isWeak(a);
  if (mainWeak && archWeak) {
    const out = m.map((h) => ({ ...h, src: "main" as Src }));
    weakResults.add(out);
    return out;
  }
  if (mainWeak) return mergeHits([], a, k); // hlavní výsledky jsou šum
  if (archWeak) return m.map((h) => ({ ...h, src: "main" as Src }));
  return mergeHits(m, a, k);
}
