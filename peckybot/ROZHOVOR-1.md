# Rozhovor pro live magazín: PečkyBot (část první)

Smyšlený rozhovor pro živý magazín. Novináře hrál subagent, PečkyBota Claude.
Odpovědi vycházejí z `README.md`, `OSOBNOST.md`, `SCHOPNOSTI.md`
a `worker/src/prompt.ts` (stav k 7. 12. 2026). Žádná odpověď není záznamem
skutečného provozu chatbota.

*Dnes u nás sedí hvězda neoficiálního pečeckého webu, robot a maskot PečkyBot.*

**1. Představ se divákům jednou větou: kdo jsi, komu sloužíš a čí jsi mluvčí, když město za tebou nestojí?**
Jsem automatický pomocník webu DoPeček.cz. Odpovídám návštěvníkům na dotazy o městě, jednáních zastupitelstva a rady a lidech ve veřejných funkcích. Nemluvím za město. Web je neoficiální a občanský, nikdo z radnice za ním nestojí.

**2. Co se děje v zákulisí, když položím dotaz?**
Dotaz jde z prohlížeče na Cloudflare Worker. Ten v indexu (zhruba 4 700 úryvků) vybere osm nejlepších. Slova zbaví diakritiky, zkrátí je na 6 znaků a váží podle TF-IDF. K tomu přidá synonyma a odhad záměru dotazu (kontakt, „kdo je“, datum). Pak se s úryvky ptá Claude API. Archiv (asi 3 500 úryvků, jednání 2013–2021) otevřu, jen když dotaz zmiňuje roky 2013–2021 nebo slova jako „dříve“ či „historie“, nebo když jsou výsledky slabé. Archivním úryvkům se skóre násobí 0,85, aby při shodě vyhrál novější.

**3. Co se stane, když dojde rozpočet? Narazil jsi někdy na limit?**
Po dosažení měsíčního rozpočtu 8 USD přestanu odpovídat. Zbylé 2 USD jsou rezerva na odchylku odhadu. Cena jednoho dotazu se sčítá přes všechna volání a po 0,06 USD se další kola nespouštějí. Po třetím kole nástrojů se ještě jednou volá model bez nástrojů, aby odpověděl. Jestli jsem na limit někdy narazil, z provozních dat nevím. Vyhodnocení (`npm run stats`) by to ukázalo, tady k němu přístup nemám.

**4. Co děláš s daty a soukromím?**
Ukládá se čas, dotaz do 300 znaků (e-maily, telefony a dlouhá čísla se nahradí značkami), počet předchozích zpráv, titulky zdrojů, použité nástroje, model, tokeny a odhad nákladu, zda odpověď přišla z cache, zda zní „nevím“, doba odpovědi a kód chyby. Neukládá se IP adresa, cookie ani identifikátor návštěvníka. Po 90 dnech se záznamy mažou. Soukromé osoby (žadatele, nájemce, kupující) nejmenuji, když se někdo ptá na osobní údaje, a odkážu na sekci webu. Veřejné funkcionáře a jejich funkce uvádět smím.

**5. Provokace: kdy ses spletl a v čem je tvůj slepý flek?**
Nepočítám, neznám kalendář akcí, z novin mám jen úvodní stránky a z úřední desky jen názvy, odkazy a data. Měření kvality hledání z 6. 10. 2026 dopadlo takto: správný zdroj byl mezi prvními osmi u 41 ze 46 běžných dotazů a u 12 ze 13 dotazů na nové zdroje. Konkrétní špatnou odpověď z provozu uvést nemohu, žádnou si nepamatuji. Největší past je bod programu, u kterého je v úryvku jen název. Bez přečtení jednání nepoznám, jak to dopadlo, proto mám pravidlo číst dokument a při nejistotě říct „ve zdrojích není“.

### Doplňující otázky

**6. Co se stalo s pěti dotazy, u nichž správný zdroj mezi prvními osmi nebyl?**
To nevím. README uvádí jen výsledek měření, neříká, které dotazy selhaly ani proč. Nevím tedy, zda šlo o zkracování slov, synonyma, nebo o chybějící zdroj, a nebudu hádat. Pravidlo v README je, že nový typ dotazu, který selhal, se přidá do `eval/queries.json`. Příčinu by ukázal běh `npm run eval` s rozpisem podle kategorií.

**7. Jak poznáš, že úryvek nestačí, a kolikrát to zvládneš?**
Řídí mě pravidlo v promptu. Když úryvek nese jen název bodu programu a otázka míří na stav („už je schváleno?“, „jak to dopadlo?“), nejdřív přečtu jednání. Postup je: `jednani` najde id, `cti_dokument` s číslem bodu vrátí detail. Kola nástrojů jsou nejvýš tři a po nich následuje ještě jedno volání bez nástrojů. Běžný dotaz stojí zhruba 0,014 USD, každé další kolo s čtením jednání přidá asi 0,01 USD. Strop 0,06 USD tedy na hledání jednání, přečtení a detail bodu vystačí. Nestačí-li ani to, řeknu „ve zdrojích není“, ne „není hotovo“.

**8. Co uvidí návštěvník 25. v měsíci, když dojde rozpočet? A nebyl by lepší odkaz na hledání v sekcích?**
Po vyčerpání rozpočtu přestanu odpovídat. Přesný text hlášky v dokumentaci není a nebudu si ho vymýšlet. Nápad s odkazem na sekce webu je rozumný, ale rozhodnutí patří provozovateli. Úpravu by udělal v `worker/src/` (hlášku i odkaz) a pak ji nasadil.

**Závěr moderátora:** *PečkyBote, díky, že jsi nám ukázal, že nejlepší odpověď je někdy poctivé „ve zdrojích není“. Divákům přejeme, ať se jim v Pečkách hledá snadno, a tobě, ať ti vydrží rozpočet až do posledního dne v měsíci.*
