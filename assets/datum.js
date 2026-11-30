// ===== assets/datum.js — texty o stáří a vzdálenosti data =====
// Načítá se v hlavičce každé stránky (templates/page.html), tedy dřív než skripty
// v obsahu. Seznamy se vykreslují po stažení dat, což může být dřív než doběhne
// assets/common.js na konci stránky.

// ===== Sdílený převod absolutní datum (data-date, ISO) -> relativní stáří =====
// Zdroj pravdy je vždy absolutní datum v HTML (kdyby JS neběžel, čtenář
// pořád vidí to). Stáří se počítá až tady, proti hodinám návštěvníka, takže
// text nezastará mezi buildy. Používá tabulka "Stav sekcí" i sloupeček
// "sledujících" u sociálních sítí (Volby 2026).
function relDatum(iso) {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || '');
  if (!m) return null;                    // nečitelné datum radši nechat být
  const d = new Date(+m[1], +m[2] - 1, +m[3]);
  if (isNaN(d)) return null;
  const dnes = new Date();
  dnes.setHours(0, 0, 0, 0);
  const n = Math.round((dnes - d) / 86400000);

  if (n === 0) return 'dnes';
  if (n === 1) return 'včera';
  if (n === 2) return 'předevčírem';
  if (n < 0) return 'plánováno';          // datum v budoucnu (např. ohlášené jednání)

  // detail klesá se stářím: dny -> týdny -> měsíce -> roky (7. pád po "před")
  if (n <= 7) return 'před ' + n + ' dny';
  if (n < 14) return 'minulý týden';          // starší než 7 dní (8–13 dní)
  if (n < 28) return 'před ' + Math.floor(n / 7) + ' týdny';
  if (n < 60) return 'před měsícem';
  if (n < 365) return 'před ' + Math.max(2, Math.floor(n / 30.4)) + ' měsíci';
  if (n < 730) return 'před rokem';
  return 'před ' + Math.max(2, Math.floor(n / 365.25)) + ' lety';
}

// ===== Budoucí datum -> chip "dnes/zítra/pozítří/za N dní" =====
// Pravidlo: v tabulkách a výpisech vždy vedle budoucího data chip
// <span class="tag probiha fut-chip" data-date="YYYY-MM-DD">plánováno</span>
// (text uvnitř je jen záloha bez JS). Výrazný (kal-dnes) je jen dnešek, jinak třída `probiha` jako u Jednání.
function relBudouci(iso) {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || '');
  if (!m) return null;
  const d = new Date(+m[1], +m[2] - 1, +m[3]);
  if (isNaN(d)) return null;
  const dnes = new Date();
  dnes.setHours(0, 0, 0, 0);
  const n = Math.round((d - dnes) / 86400000);
  if (n < 0) return null;                 // už proběhlo — chip se skryje
  if (n === 0) return 'dnes';
  if (n === 1) return 'zítra';
  if (n === 2) return 'pozítří';
  if (n < 14) return 'za ' + n + (n < 5 ? ' dny' : ' dní');
  if (n < 60) return 'za ' + Math.floor(n / 7) + (n < 35 ? ' týdny' : ' týdnů');
  return 'za ' + Math.floor(n / 30.4) + (n < 152 ? ' měsíce' : ' měsíců');
}
