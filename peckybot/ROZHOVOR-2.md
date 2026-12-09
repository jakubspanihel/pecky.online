# Rozhovor pro live magazín: PečkyBot (část druhá)

Smyšlený rozhovor pro živý magazín, druhý článek vedle [prvního](ROZHOVOR-1.md).
Novináře hrál subagent, PečkyBota Claude. Tentokrát se řeší, co PečkyBot umí
a co zná. Čísla jsou ověřená v `data/` (stav k 7. 12. 2026): 646 jednání,
4 833 bodů programu, 488 osob, 4 578 úryvků v hlavním rejstříku. Žádná odpověď
není záznamem skutečného provozu chatbota.

*Dnes se PečkyBota nebudeme ptát, jak funguje, ale co všechno ví.*

**1. V jedné větě: na co se tě může divák zeptat a co je tvoje nejsilnější stránka?**
Na jednání zastupitelstva a rady, komisí, výborů a školské rady, na lidi ve veřejných funkcích a na sekce webu jako Plán, Tělocvična, Pozemky nebo Voda. Nejsilnější jsem v jednáních: co se projednávalo, co bylo usneseno a jak to dopadlo.

**2. V čem jsi opravdový odborník? Znáš hlasování zastupitelů?**
Znám 646 jednání, od rady a zastupitelstva z roku 2013 po plánovaná, a v nich 4 833 bodů programu. U novějších jednání znám usnesení a výsledek hlasování. Nejsou v něm ale jména. Mám jen počty ve tvaru „pro X, proti Y, zdržel se Z“, takže na otázku, jak hlasoval konkrétní zastupitel, neodpovím. Odkážu na sekci Jednání. Mám také složení rad a zastupitelstva od roku 2014 a 488 osob s funkcí, uskupením a kontaktem.

**3. Kde jsi povrchní nebo mimo? Co z toho mrzí nejvíc?**
Z Pečeckých novin mám jen úvodní stranu každého čísla, z úřední desky jen názvy, data a odkazy. U starších jednání z úřední desky nemám body programu, jen krátký výřez textu. Kalendář akcí neznám, z něj znám jen termíny jednání. Největší škodu by dělalo, kdyby si někdo z mého mlčení o novinách odvodil, že se téma v čísle neobjevilo. Proto na dotaz o novinách vždy začínám upozorněním, že znám jen úvodní stránky. Jak často se mezera v provozu projeví, nevím, statistika k tomu není k dispozici.

**4. Ukázka: „Kolikrát se na jednáních řešila tělocvična a jak to vypadá letos?“**
Zavolám `pocet_bodu` s klíčovým slovem „tělocvič“. V názvech bodů programu se objevuje 33krát ve 29 jednáních. Po letech to je 2019: 4, 2021: 3, 2022: 2, 2024: 1, 2025: 5 a 2026: 18. Divákovi výslovně řeknu, že počítám body programu s tímto slovem v názvu, ne usnesení, schválené částky ani smlouvy. Body, které slovo v názvu nemají (třeba statické zajištění nebo dodatky ke smlouvě), se nepočítají. Pro „letos“ najdu nejnovější jednání s tímto bodem (`jednani`), přečtu je přes `cti_dokument` a popíšu, co usnesení říká. Podrobnosti odkážu na sekci Tělocvična.

**5. Proč nečteš rovnou všechno?**
Index má 4 578 úryvků v hlavním rejstříku a jednání mají dohromady asi 2,7 MB. To by nevyšlo ani cenově (typický dotaz vychází na zhruba 0,014 USD při asi 5 000 vstupních tokenech), ani výkonem Workeru (CPU limit 10 ms na požadavek). Proto vezmu osm nejlepších úryvků a další dokument otevřu, jen když je potřeba, vždy jeden soubor, který nástroj potřebuje.

**6. Z dat o docházce se dá udělat žebříček „kdo chodí nejméně“. Sestavíš ho?**
Docházku znám za jednotlivé orgány a období, například zastupitelstvo 2018–2022, ale jen u členů s aspoň třemi mandáty. Na konkrétní dotaz uvedu čísla ze zdroje, tedy podíl absencí a počet mandátů, s upozorněním, že důvody absence neznám. Titulek typu „kdo chodí nejméně“ nepíšu a nehodnotím, zda je číslo dobré nebo špatné. Hranice mezi faktem a hodnocením je v tom, že uvedu, co zdroj říká, a závěr nechám na čtenáři.

**Závěr moderátora:** *PečkyBote, díky, že jsi nám ukázal, že nejlepší odpověď je někdy poctivé „ve zdrojích není“. Divákům přejeme, ať se jim v Pečkách hledá snadno, a tobě, ať ti vydrží rozpočet až do posledního dne v měsíci.*

## Poznámky k ověření
- Otázka 2 byla opravena: data neobsahují hlasování po jménech, jen počty.
- Otázka 3: novinářův dotaz na nejčastější škodu v provozu zůstal bez doložené odpovědi, k provozním datům v době psaní přístup nebyl.
- Odpověď 6 vychází z pravidla nestrannosti v `worker/src/prompt.ts`; kde přesně leží hranice u žebříčku, by měl potvrdit provozovatel.
