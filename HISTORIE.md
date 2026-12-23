> **Uzavřený archiv do 23. 12. 2026.** Nové záznamy se sem nepřipisují; deník běhů je ve zprávách commitů (`git log`).

23. prosince 2026 (Voda, jen celková cena). `content/voda.html`: ve srovnání s okolními obcemi zrušen přepínač Celkem / Vodné / Stočné, graf ukazuje jen celkovou cenu a rozpad je v popisku bodu. `voda/README.md`: popis upraven.

23. prosince 2026 (agent PečkyBot se jmenuje Muse). Na žádost
uživatele je `PECKYBOT.md` přejmenovaný na `MUSE.md` a zmínky o agentovi
v `CLAUDE.md`, `KOMUNIKACE-AI.md`, README sekcí a tomto deníku mluví
o Muse. Muse commituje jako `Muse <dopecek@gmail.com>`. Maskot, chatbot
`/peckybot/` a účty Pečky Bot a @peckybot se jmenují stejně.

23. prosince 2026 (Voda, chybějící roky v Pečkách). `voda/ceny.json`: doplněno stočné 2024 (60,14 Kč bez DPH, dopočtené z RM 6. 1. 2025) a ceny s DPH za 2017 (sazba 15 %); upraven text o chybějících rocích. `content/voda.html`: graf ukáže i rok, kde je známé jen stočné. `voda/README.md`: kde už se hledalo. Roky 2012, 2013 a vodné 2024 se nenašly.

23. prosince 2026 (Voda, srovnání s okolím). `content/voda.html`: graf „Vývoj ceny vody“ srovnává Pečky s okolními obcemi z `voda/ceny-v-okoli.json` (přepínač Celkem / Vodné / Stočné, tabulka se zdroji), checkboxem „Srovnat s okolními obcemi“ jde vypnout na původní graf s haváriemi. `voda/README.md`: popis zobrazení. `README.md`: řádek Vody ve „Stav sekcí“.

23. prosince 2026 (Okolo Peček). Sekce `/okolo/` přejmenována z „Pro přespolní“ (`content/okolo.html`, `assets/footer.html`, `scripts/build.py`, `scripts/peckybot_sources.py`, `og-image.png`, zmínky v `CLAUDE.md`, `README.md` a sekci Voda). Mapa má k devíti obcím správního obvodu 15 sousedních obcí (`okolo/update-mapa.py`, `okolo/mapa.json`); perex a zdroj to vysvětlují. Generátor se OpenStreetMap hlásí obecným názvem bez e-mailu.

23. prosince 2026 (vodné a stočné v okolí, úřední desky). `voda/ceny-v-okoli.json`: z úředních desek obcí a jejich archivních kopií doplněny starší ceny. Cerhenice 2014 a 2017–2021, Tatce stočné 2021 a 2023–2025, Dobřichov stočné 2018 a 2019, Ratenice stočné 2022. U Radimi a u vodného Vrbčan a Tatců nic nenalezeno; soubor s cenami Ratenic pro rok 2024 už dostupný není. `voda/README.md`: postup dohledání v archivu. Na webu se nic nemění.

23. prosince 2026 (kontrola sociálních sítí, všechny účty). Projito 53 účtů v O webu. `content/owebu.html`: Pravoslavná obec 472→475 členů, Hospůdka na hřišti 630→631, DC Glow 561→563, TJ Sokol 250→255 sledujících (řádek posunut před Tenis Spartak), Instagram Pečky NEXT 158→157 a streetpeopleofpecky 1 179→1 180; nová aktivita u 11 účtů (Máme rádi Pečky, Švejnohová, Pramínek, Hospůdka na hřišti, Siňorita, DC Glow, Pečky NEXT na Facebooku i Instagramu, Hospoda na hřišti, ZŠ Pečky, TJ Sokol); poznámka „Snímek k“ na 23. 12. Asia&Wok: datum posledního příspěvku nešlo přečíst, zůstává 11. 1. 2019. Monitoring Facebooku města: od 18. 12. žádný nový příspěvek, upraveny počty reakcí u 3 prosincových (`content/fbmonitoring.html`, `lastmod` v `scripts/build.py`). Zhlédnutí záznamů zastupitelstva beze změny (11 259). Vygenerované stránky do commitu nejdou: v pracovním stromu je souběžně rozpracované přejmenování sekce Okolo Peček.

23. prosince 2026 (OG obrázky: oprava sazby). Znovu vykresleno 13 obrázků `og-image.png` (dotace, o-webu, okolo, pokladna, pozemky, prostory, smlouvy, zakazky, volby a volby/2014–2026) ve vzhledu shodném s obrázky z Figmy: červená linka už nezasahuje do nadpisu, u Pro přespolní popisek nezakrývá tlačítko (skrytý konec věty nahrazen zněním „Obce kolem Peček na jedné mapě“) a z ilustrací zmizely útržky sousedních kreseb.

23. prosince 2026 (vodné a stočné v okolí). Nový soubor `voda/ceny-v-okoli.json`: ceny v devíti obcích ze sekce Pro přespolní, podle obce od roku 2011 (Pečky), 2013 (Dobřichov, Plaňany), 2016 (Chotutice), 2020 (Vrbčany) a 2025 (Cerhenice) do roku 2027 (Cerhenice, Tatce a Plaňany). U Radimi cena nedohledána. Prošel se i Facebook obcí: přibyly ceny Plaňan pro rok 2027 (74,39 a 69,00 Kč s DPH), příspěvek z roku 2018 potvrzuje jejich sazby 2018 a 2019; u ostatních obcí tam starší ceny nejsou. `voda/README.md`: popis souboru a zdrojů. Na webu se nic nemění.

23. prosince 2026 (Na oběd, kontrola 9:30). U Marka přepsán lístek na 23. 12. ze zvětšené fotografie (zveřejněna 8:31) do `naobed/data/u-marka-pecky/2026-12.json`; Siňorita (nejnovější lístek 22. 12.) a U Stříkačky (24. 11.) bez dnešního menu i oznámení, jen označena kontrola; školní jídelna bez jídelníčku na 23. 12. (další den v archivu 4. 1. 2027), nový týden ze školy nic nepřidal. Řádek „Na oběd“ ve „Stavu sekcí“ přepsán.

23. prosince 2026 (kontrola sociálních sítí a nových akcí, denní běh Muse) — NEÚPLNÉ. Přihlášeně jako Pečky Bot projito příspěvků u 14 nejstarších účtů po lhůtě z 55 v O webu (OVT Pečky, Pečecká desítka, U Marka, Asia&Wok, FitPečky, skupiny Lidé pro Pečky, Pravoslavná obec, Hospůdka na hřišti a NAŠE PEČKY, ODS Pečky, Hasiči JPO II, Pečky virtuálně, Pečky Pečákům, ZUŠ Pečky), bez blokace; po lhůtě zůstává 72 zdrojů. `content/owebu.html`: Pravoslavná obec 468→472 členů, NAŠE PEČKY 569→570; nová aktivita U Marka (23. 12.), ZUŠ (22. 12.), Pečecká desítka a NAŠE PEČKY (21. 12.); Asia&Wok poslední příspěvek 11. 1. 2019. Nové akce: žádné nalezeny (projito 14 z 55); Silvestr v hospůdce 31. 12. 17:00 už v Kalendáři byl, doplněn doklad z plakátu 19. 12. (`kalendar/akce.json`). Změny provozu: Pizza Burger Pečky zavřeno 24. 12. 2026 – 1. 1. 2027 podle sdíleného příspěvku ve skupině NAŠE PEČKY (Kalendář pro to nemá soubor, jen záznam tady); sběrný dvůr, sirény a svoz beze změny. Aktuality města: 2 ze 2 stran, 9 položek, od 22. 12. nic nového (nejnovější nález klíčů 17. 12.); kalendář města do ledna 2027: jen výstava betlémů do 31. 12., už zapsaná. `jednani/update-youtube.py`: 11 259 zhlédnutí u 36 záznamů (+12, nejvíc ZM 6/2026 1 003), `content/youtube.html` a `lastmod` v `scripts/build.py` na 23. 12. `kalendar/nove-akce-stav.json`: příspěvky 14 účtů na 23. 12. Monitoring Facebooku města, sportovní hala a ČKA Pečky tento běh neřešeny.

22. prosince 2026 (odkaz na výřez z novin v detailu jednání). Ve „Zdrojích“ detailu zastupitelstva je odkaz „Článek v Pečeckých novinách“, který otevře celoobrazovkové okno s výřezem a tlačítkem „Zavřít“. Odkaz vzniká automaticky z `noviny/zastupitelstvo.json` (build zapisuje `noviny_clanek` do `data.json` jednání); `scripts/build.py`, `assets/jednani-detail.js`, `assets/styles.css`, `noviny/README.md`.

22. prosince 2026 (úprava Pečecké noviny vs. DoPeček.cz). Na `/noviny/zastupitelstvo.html` je vpravo místo widgetu „Ze zastupitelstva“ náhled článku z detailu jednání (titulek, perex, tlačítko „Celý článek“ na stránku jednání); u zasedání bez titulku článku (26. 2. 2025) zůstal původní widget. Změna v `render_noviny_zastupitelstvo()` ve `scripts/build.py`, perex a poznámka v `content/zastupitelstvo.html`, popis v `noviny/README.md`.

# Historie změn webu

Chronologický deník běhů a úprav, nejnovější nahoře. Přesunuto z
kořenového `README.md` (sekce „Poslední aktualizace“). Aktuální stav sekcí
je v tabulce „Stav sekcí“ v `README.md`; sem patří podrobnosti běhu.

22. prosince 2026 (Jednání: články k dalším 117 jednáním). Blok „## Článek“ doplněn u zbývajících Rad od 12. 4. 2021 do 22. 5. 2023 a u zastupitelstev 16. 6. 2021 až 13. 11. 2024 (včetně ustavujícího zasedání 20. 10. 2022); články mají nyní všechna jednání Rady a zastupitelstva se zápisem, tedy 305. Texty vycházejí z programu, usnesení a u zastupitelstev ze strojového přepisu nebo ze shrnutí; u starších jednání bez důvodových zpráv jen z programu a usnesení.

22. prosince 2026 (Jednání: články k dalším 43 jednáním). Blok „## Článek“ doplněn u Rad od 29. 5. 2023 do 11. 3. 2024 a zastupitelstev 9. 8., 20. 9., 29. 11. a 20. 12. 2023 a 21. 2. 2024; texty vycházejí z programu, usnesení a u zastupitelstev ze strojového přepisu.

22. prosince 2026 (Jednání: články k dalším 44 jednáním). Blok „## Článek“ doplněn u Rad od 18. 3. 2024 do 10. 2. 2025 a zastupitelstev ( 15. 5., 19. 6., 11. 9. a 18. 12. 2024 a 26. 2. 2025); texty vycházejí z programu, usnesení a u zastupitelstev ze strojového přepisu.

22. prosince 2026 (Jednání: články k dalším 5 jednáním). Blok „## Článek“ doplněn u Rad 17. 2., 24. 2., 3. 3. a 10. 3. 2025 a zastupitelstva 26. 2. 2025 (odměny neuvolněných zastupitelů, změna katastrální hranice); texty vycházejí z programu, usnesení a u zastupitelstva ze strojového přepisu.

22. prosince 2026 (Jednání: články k dalším 8 jednáním). Blok „## Článek“ doplněn u Rad 17. 3., 24. 3., 31. 3., 7. 4., 14. 4., 28. 4. a 5. 5. 2025 a zastupitelstva 2. 4. 2025 (čestná občanství a pamětní medaile k 100. výročí povýšení Peček na město).

22. prosince 2026 (Jednání: články k dalším 7 jednáním). Blok „## Článek“ doplněn u Rad 12. 5., 19. 5., 26. 5., 2. 6., 9. 6., 16. 6. a 23. 6. 2025; stejné podklady a pravidla jako v předchozích dávkách.

22. prosince 2026 (Jednání: články k dalším 13 jednáním). Blok „## Článek“ doplněn u Rad 25. 6.–29. 9. 2025 (30. 6., 7. 7., 14. 7., 21. 7., 28. 7., 11. 8., 18. 8., 25. 8., 1. 9., 8. 9., 29. 9.) a zastupitelstev 25. 6. a 17. 9. 2025; články mají stejné podklady a pravidla jako předchozí dávky.

22. prosince 2026 (Jednání: články k dalším 23 jednáním). Podle `jednani/INSTRUKCE-shrnuti-schuzky.md` doplněn blok „## Článek“ u Rad 15. 9., 22. 9., 6. 10., 13. 10., 20. 10., 3. 11., 10. 11., 24. 11., 1. 12., 8. 12. a 15. 12. 2025, 5. 1., 12. 1., 19. 1., 26. 1., 2. 2., 9. 2., 16. 2., 23. 2. a 2. 3. 2026 a zastupitelstev 12. 11. a 17. 12. 2025 a 4. 3. 2026. Články vycházejí z programu, důvodových zpráv, usnesení a u zastupitelstva ze shrnutí se strojovým přepisem záznamu, bez citací. U Rady 3. 11. 2025 (poplatek za odpad) a ZM 17. 12. 2025 (rozpočet 2026) články navazují na pozdější rozhodnutí z prosince 2026.

22. prosince 2026 (Jednání: dalších 20 článků). Podle `jednani/INSTRUKCE-shrnuti-schuzky.md` doplněn blok „## Článek“ do souborů `jednani/shrnuti/` u dalších 20 jednání se zveřejněným zápisem: Rada 9. 3., 16. 3., 23. 3., 30. 3., 13. 4., 20. 4., 27. 4., 4. 5., 11. 5., 18. 5., 25. 5., 1. 6., 8. 6., 15. 6., 22. 6., 29. 6. a 13. 7. a zastupitelstvo 22. 4., 25. 5. a 24. 6. 2026. Články vycházejí z programu, důvodových zpráv, usnesení a u zastupitelstva ze shrnutí se strojovým přepisem záznamu; jsou bez citací. Nejdůležitější témata zůstala beze změny. U úvěru na tělocvičnu článek vede od doporučení rady (13. 4. a 8. 6.) přes schválení nabídky UniCreditBank (22. 4.) po zrušení a úvěr 100 mil. Kč od České spořitelny (24. 6.).

22. prosince 2026 (Jednání: články k 20 jednáním a úpravy detailu jednání). Podle `jednani/INSTRUKCE-shrnuti-schuzky.md` doplněn blok „## Článek“ do souborů `jednani/shrnuti/` u 20 jednání se zveřejněným zápisem, která měla dosud jen starší „## Shrnutí“: Rada 20. 7., 10. 8., 17. 8., 24. 8., 31. 8., 7. 9., 14. 9., 21. 9., 5. 10., 12. 10., 19. 10., 26. 10., 2. 11., 9. 11., 16. 11., 23. 11., 30. 11. a zastupitelstvo 26. 8., 16. 9. a 7. 10. 2026. Nejdůležitější témata zůstala beze změny; články vycházejí z programu, důvodových zpráv, usnesení a u zastupitelstva ze shrnutí se strojovým přepisem záznamu, bez citací (mluvčí nejsou v přepisu jednoznační). Detail jednání (`assets/jednani-detail.js`, `assets/styles.css`, `scripts/build.py`, `content/jednani-detail.html`): běžné záhlaví a patička webu místo okna se „Zavřít“, přehrávač YouTube, datum a avatary v levém sloupci, sbalitelný článek s tlačítkem „Zobrazit celý článek“, poznámka o autorovi s avatarem PečkyBota na konci článku, odkazy „Další“ a „Předchozí“ napříč všemi typy jednání jako plovoucí lišta. Karty jednání na Domů mají jen tlačítko „Detail jednání“. Do `jednani/pecky-jednani.json` přibylo pole `links.souvisejici` (odkaz na související příspěvek, u ZM 10/2026 video na Facebooku města) a do skillu `DoPecek-facebook-monitoring` pravidlo, že se takový příspěvek doplní mezi zdroje jednání.
22. prosince 2026 (pravidla popisků: závazné pro každé publikování). `MUSE.md` má novou sekci „Publikování na sociální sítě“: před každým publikováním příspěvku nebo Story na Facebook či Instagram se přečte `jednani/instrukce-prispevek-na-socialni-site.md` a řídí se jím (jeden zdroj pravdy, obsah se nikde neduplikuje); dosavadní odkaz jen v sekci Jednání tím nahrazen. Stejný závazný odkaz přidán do skillů a instrukcí naplánovaných běhů Muse mimo repo.

22. prosince 2026 (pravidla popisků: oprava mezer). Na `jednani/instrukce-prispevek-na-socialni-site.md` nově odkazuje `MUSE.md` i `jednani/README.md`; perex upřesněn jako druhý řádek bloku ## Článek; doplněna záloha, když zápis existuje dřív než článek (příspěvek až s článkem, jinak náhradní popisek ke schválení); šablony RM/ZM a Pečeckých novin ukazují https:// odkaz pro Facebook a prostý tvar pro Instagram.

22. prosince 2026 (pravidla popisků na sociální sítě). Nový soubor `jednani/instrukce-prispevek-na-socialni-site.md`: návrh pravidel textových popisků příspěvků Muse na Facebook a Instagram (dosud žádná psaná pravidla nebyla) a přehled typů příspěvků — kalendář Story, jednání RM a ZM, pozvánka na ZM, Na oběd, Pečecké noviny, ruční nápady a jednorázové výstrahy — s platformou, formátem, šablonou popisku, hashtagy a schvalováním. Návrh ke schválení uživatelem. Doplněno týž den: odkaz v popisku přímo na detail jednání (`/jednani/RRRR-MM-DD-typ/`), tón odkazem na copywriting v `CLAUDE.md` a `peckybot/OSOBNOST.md`, poloha „Velkovesnice Pečky“ kde to konektor dovolí (nahrazuje zákaz z 15. 12.) a rozbor vložení celého článku k jednání (Instagram limit 2 200 znaků, Facebook technicky ano). Rozhodnutí uživatele týž den: poloha se nepřidává vůbec (i v `MUSE.md`), článek k jednání v popisku jen jako titulek + perex a výzva „Celý článek na: [odkaz na detail]“, přidány ASCII ukázky všech typů příspěvků.

22. prosince 2026 (postupy rutin: jeden zdroj pravdy v README). Postupy všech 19 rutin `DoPecek-*` přesunuty ze skillů do README příslušných sekcí („Postupy rutin (jeden zdroj pravdy)“; kořenové rutiny commit/dev-server/update do kořenového `README.md`), včetně detailních postupů z dosavadních `automation-*.md` (jednani, kalendar, o-webu), které byly zrušeny a odkazy na ně přepsány na README. Skilly v `_claude_skills/` jsou teď jen spouštěče s odkazem na README; pomocný kód (`snapshot.py`, `capture.js`) zůstal vedle skillů. Obsah postupů se neměnil, jen přesunul.

22. prosince 2026 (Nové akce ze sociálních sítí, denní běh) — NEÚPLNÉ. Projito Události u 6 z 8 denních účtů (Město Pečky, KS Pečky, knihovna, TJ Sokol, Vzdělávací centrum, skupina Máme rádi Pečky; žádná nadcházející událost) a příspěvky u 6 (Město, KS, knihovna, Vzdělávací centrum, Pečecké služby, TJ Sokol), plus Aktuality města (2 strany, vše už v Kalendáři). Nové akce: žádné nalezeny (projito 6 z 8 denních účtů). Změny provozu: kancelář Pečeckých služeb 28.–31. 12. už zapsána. Po lhůtě zůstává: Události u Pečeckých služeb a Siňority (záložka se nevykresluje), Příspěvky u skupiny a Siňority, fotky u všech 8 denních účtů, Instagram (AFK, Pramínek, Naše Pečky, Pečky NEXT), sportovní hala (ParkHala) nezkontrolována, ČKA Pečky nezkontrolována. Aktualizován `kalendar/nove-akce-stav.json`.

22. prosince 2026 (Na oběd, denní běh). U Marka a Siňority přepsán lístek na 22. 12. do `naobed/data/<id>/2026-12.json`; U Stříkačky bez nového menu (nejnovější lístek z 24. 11.), jen označena kontrola; školní jídelna už měla jídelníček na 22. 12. Řádek „Na oběd“ ve „Stavu sekcí“ přepsán.

21. prosince 2026 (Monitoring Facebooku města, týdenní běh). Znovu stažen rozběhnutý měsíc 2026-12 (16 příspěvků, poslední z 18. 12.; nový příspěvek od 19. 12. nepřibyl). Obnoveny počty reakcí, komentářů a sdílení u 5 příspěvků (např. album z 2. 12.: 7 118 reakcí, 3 717 sdílení), popisy a texty zachovány. `content/fbmonitoring.html` přegenerován `summary.py`, `lastmod` v `EXTRA_PAGES['fbmonitoring']` (`scripts/build.py`) na 21. 12., stav k 21. 12. v `o-webu/facebook-monitoring/README.md` a řádek O webu ve „Stavu sekcí“ v `README.md`.

21. prosince 2026 (Nové akce ze sociálních sítí, denní běh). Projito 8 z 8 denních účtů po lhůtě (Události, příspěvky, fotky; ostatní účty v lhůtě). Fotky: první dlaždice u všech 8 beze změny oproti značce. Události: u Pečeckých služeb a Siňority se záložka nevykreslila (mezera, žádná budoucí událost u ostatních). Nová položka v Kalendáři: Kancelář Pečeckých služeb uzavřena 28.–31. 12. 2026 podle příspěvku z 21. 12. (`kalendar/akce.json`, odkaz míří na profil, URL příspěvku se nepodařilo získat). Změny provozu: kromě tohoto uzavření kanceláře žádné; sběrný dvůr a svoz beze změny. Aktuality města (2 ze 2 stran) a ČKA Pečky (program 2026 bez budoucích termínů): beze změny. Sportovní hala (`kalendar/sportovni-hala.json`, týdny 21. 12. – 28. 3. 2027): 10 rezervací změnilo stav na potvrzeno (3.–8. 1.), nově AFK Pečky-dorost 21. 12., Soukromá akce 23. 12. (nepotvrzeno, v době uzavření haly) a středeční Basket U14 16:30–18:00 od 6. 1. do 24. 3.; týden od 29. 3. se nečetl (mimo tříměsíční okno). `kalendar/nove-akce-stav.json`: data kontrol denních účtů; `kalendar/udalosti.json`, `kalendar.ics`, `posledni-pridane.json` přegenerovány, Google Kalendář synchronizován. `README.md`: řádek Kalendář.

21. prosince 2026 (denní běh Na oběd). U Marka: nové menu na 21. 12. (`naobed/data/u-marka-pecky/2026-12.json`, `naobed/menu.json`). Siňorita (nejnovější lístek 18. 12.) a U Stříkačky (24. 11.) bez dnešního menu i oznámení, označeno jako zkontrolováno. Školní jídelna už měla jídelníček na 21. 12. (přeskočeno). Přegenerován `/naobed/`, řádek „Na oběd“ ve Stavu sekcí přepsán.

21. prosince 2026 (zdroj ČKA Pečky, zpětná kontrola akcí 2026). Do `sources.json` přidán zdroj `cka-pecky` (https://www.krestanskaakademie.cz/pecky/) a odkaz v O webu → Odkazy (`content/owebu.html`). Program 2026 z té stránky porovnán s `kalendar/akce.json`: zpětně doplněno 12 přednášek a koncertů z ledna až října 2026 (14. 1., 28. 1., 11. 2., 25. 2., 11. 3., 8. 4., 15. 4., 25. 4. koncert, 6. 5., 3. 6., 17. 6. a Setkání nad knihou 14. 10.; pořadatel Kulturní středisko, doklad `cka-pecky`), k 8 existujícím záznamům září–prosinec doplněn doklad ČKA. Rozpor: web ČKA řadí „Tajemnou říši loutek“ na 4. 11. a „Pohádky“ na 18. 11., plakát v Pečeckých novinách 10/2026 má Pohádky 4. 11. — ponecháno podle plakátu, rozpor zapsán do `note`. Přednáška 25. 3. (Mosela a Rýn) není zapsána: byla přeložena na 15. 4. (potvrdil uživatel). Pohádky potvrzeny na 4. 11. podle plakátu. `kalendar/automation-nove-akce.md`: nový krok 5c (čtení stránky ČKA při kontrole akcí). Kalendář přegenerován a synchronizován.

21. prosince 2026 (kontrola sociálních sítí). Přečteno všech 55 účtů v O webu přes Chrome (48 Facebook, 7 Instagram, 1 YouTube; 2 odkazy na weby bez čísel). `content/owebu.html`: změněné počty — Pravoslavná obec (skupina) 446→468 (+22), Pečky srdcem 146→151 (+5), DC GLOW 556→561 (+5), NAŠE PEČKY – komunita 565→569 (+4), Pramínek FB 932→935 (+3), Vinotéka 306→307, Pečky NEXT FB 335→336, Siňorita 623→624, Lidé pro Pečky 58→59, YouTube 108→109 odběratelů, Instagram: Nejen kavárna u Radu 529→532, Hospoda na hřišti 272→273, streetpeopleofpecky 1 181→1 179, AFK 366→365, Švejnohová 978→977. Nová aktivita u 22 účtů (např. Spolek železničních modelářů 20. 12., Pečecké služby 21. 12., Vinotéka 20. 12.). Facebook Western Saloon (2024), Samer Kebab (květen 2025) a Hasiči JPO II (květen 2026) dlouhodobě bez příspěvku; Asia&Wok: datum nelze přečíst (mezera). `jednani/update-youtube.py`: 11 247 zhlédnutí u 36 záznamů, `content/youtube.html` a `lastmod` v `scripts/build.py` na 21. 12.; poslední video ZM 10/2026 (16. 12.). Monitoring Facebooku města a hledání akcí tento běh neřešeny (má vlastní běhy).

21. prosince 2026 (Článek: rozložení citací). Instrukce §5: citací 1–4, u článku nad 6 000 znaků 1–6, rozložit napříč článkem (zpravidla jedna na oddíl, nejvýš dvě, aspoň jedna ve druhé polovině). Do článku ZM 10/2026 přidány dvě citace z přepisu (Švejnohová k termínům v kontrolním výboru, Katrnoška ke sportovní komisi); celkem šest, v oddílech Rozpočet, Odpad, Kontrolní výbor, Diskuse.

21. prosince 2026 (zrušena stránka Nejdelší body jednání). Odstraněna podstránka `/jednani/nejdelsi.html` bez náhrady: `content/nejdelsi.html`, záznam v `EXTRA_PAGES` (`scripts/build.py`), odkaz v odstavci „Související“ v `content/jednani.html`, položka v rejstříku PečkyBota (`scripts/build_peckybot_index.py`), krok 8d v `jednani/automation-kontrola-usneseni-cz.md`, odstavec v `jednani/README.md`, řádek v tabulce `CLAUDE.md` a odkaz v článku ZM 10/2026. Značka 🔥 u nejdelšího bodu v rámci jednoho jednání zůstává.

21. prosince 2026 (Článek: Související). Pod oddílem článku lze přidat řádek `+ Související: …` s odkazy na sekce webu, usnesení a body jednání (`_souvisejici_html()` v `scripts/build.py`, pilulky v `assets/styles.css`, PečkyBot řádek přeskakuje, osoby se neuvádějí). Pravidla v `INSTRUKCE-shrnuti-schuzky.md` §5. Doplněno do 8 oddílů článku ZM 10/2026.

21. prosince 2026 (Články: RM 44, RM 45, ZM 8, ZM 9). Články RM 44/2026 (7. 12.) a RM 45/2026 (14. 12.) přepsány podle nových pravidel (mezititulky, podrobnosti z důvodových zpráv, navazující rozhodnutí zastupitelstva 16. 12.), bez citací (bez přepisu). Články ZM 9/2026 (25. 11.) a ZM 8/2026 (4. 11., ustavující) napsány z přepisů záznamu místo dřívějšího bloku „Shrnutí“; citace s avatarem (obrys v barvě uskupení, bez svislého pruhu). Soukromá jména ve článcích: Michal Miller (dotaz z chatu), Tomáš Vodička a František Pospíšil (občané v diskusi), Karel Krištoufek, Milan Urban (bývalí zastupitelé), Šárka Jedličková (člen finančního výboru, nepřítomná); žadatelé o odkup pozemku (zakryto) neuvedeni; RM 45: Adam Syrůček (zdravotní stav).

21. prosince 2026 (Článek: citace s avatarem). Vybrané citace se v článku píšou jako samostatný odstavec `> Jméno (id), funkce: „text“`; `_zaznam_shrnuti()` je vykreslí jako `blockquote.zaznam-clanek-citat` s avatarem z Lidí (`_avatar_html`), styl v `assets/styles.css`; PečkyBot dostává „Jméno, funkce: „text““. V článku ZM 10/2026 jsou takto 4 citace (Schulz, Švejnohová, Paluska, Fejfar). Instrukce §5 a vzor §8 doplněny.

21. prosince 2026 (Článek: mezititulky). Instrukce `INSTRUKCE-shrnuti-schuzky.md` §5 nově ukládají dělit tělo článku na oddíly s vlastním mezititulkem (řádek `### Text`) kvůli čitelnosti; `scripts/build.py` je vykresluje jako `h4.zaznam-clanek-nadpis` (styl v `assets/styles.css`), `scripts/peckybot_sources.py` z nich pro PečkyBota odstraňuje `#`. Článek ZM 10/2026 přegenerován s 10 mezititulky, vzor v §8 shodný se souborem. Barva mezititulků podle typu jednání: rada bordó, zastupitelstvo cyan, ostatní barva textu (`data-typ` na `#panel-jednani-strana` a na dialogu `.zaznam-clanek`).

20. prosince 2026 (Domů: tlačítko „Článek“, na žádost uživatele). Karty jednání s blokem „## Shrnutí“ mají tlačítko „Článek“, které otevře okno „PečkyBot píše článek“; okno má vlastní adresu `/#shrnuti-<typ>-<datum>` a zavře ho i „zpět“ (`scripts/build.py`, `content/domu.html`). Popisy upraveny v `domu/README.md`, `jednani/README.md`, `jednani/INSTRUKCE-shrnuti-schuzky.md` a `CLAUDE.md`. Instrukce `jednani/INSTRUKCE-shrnuti-schuzky.md` §5 přejmenována na „Článek“ a přepsána na zpravodajský článek (titulek do 70 znaků, perex do 3 vět, obrácená pyramida, citace, ~3 000 znaků; vzorový výstup §8 je ZM 10/2026, jehož článek je rozšířený na tento rozsah); build (`_zaznam_shrnuti()`) a PečkyBot čtou nový blok „## Článek“ i starší „## Shrnutí“, nový titulek a perex mají styl v `assets/styles.css`. Článek se píše až k zveřejněnému zápisu (instrukce §5; build bez `links.minutes` tlačítko nevykreslí, z RM 46/2026 odebrán blok z pozvánky). Článek je v detailu jednání v bílé kartě jako Program, v pravém sloupci nad ním, s nadpisem „PečkyBot shrnutí“ a dovětkem „(článek od AI)“ (tlačítko v detailu zrušeno; stejný nadpis má okno na Domů), zvýraznění je tučně místo žlutého podkladu, citace kurzívou. Pravidla článku rozšířena (až 10 000 znaků, detaily z přepisu, přepis jako primární zdroj u bodů s krátkým zápisem, jména občanů a soukromé okolnosti s upozorněním ve výpisu, zvýraznění `==…==` žlutě v okně Článek); článek ZM 10/2026 přepsán (cca 8 000 znaků). Čísla usnesení v článku vedou na detail v sekci Usnesení (`/usneseni/#UZ-103-10/26`, `_odkazy_na_jednani()` v `scripts/build.py`), článek ZM 10/2026 doplněn o UZ-101-10/26 a všechna čísla jsou celá. Články v novém tvaru napsány u RM 44/2026 (7. 12.), RM 45/2026 (14. 12.) a ZM 10/2026 (16. 12.; včetně dvou citací ze strojového přepisu) v `jednani/shrnuti/`; ostatní soubory zůstávají s blokem „Shrnutí“. Totéž tlačítko je i v detailu jednání (první v řadě s Videem a Audiem; `assets/jednani-detail.js`, `scripts/build.py`).

20. prosince 2026 (Insta šablony, oprava PNG exportu). V exportu karty Jednání se datum překrývalo s druhým řádkem zalomeného nadpisu „Zastupitelstvo č. 10/2026“: karta je flex sloupec s pevnou výškou a nadpis se v SVG klonu smrštil zpět na výšku jednoho řádku. Hlavička a patička se v exportním klonu nesmějí smršťovat (`flex-shrink:0`, zrušené `max-height`/`flex-basis`), místo uvolní seznam témat; stejná ochrana doplněna do šablon Usnesení, Kalendář a Pečecké noviny (`content/*-insta.html`, přegenerováno buildem).

20. prosince 2026 (Nové akce ze sociálních sítí a kontrola počtů, pilot Muse, NEÚPLNÉ). Po lhůtě bylo na začátku 48 zdrojů u 16 účtů z 54 ve stavovém souboru (8 denních, 8 třídenních; Instagram a ostatní skupiny v lhůtě). Skupina Máme rádi Pečky projita strukturovaně (nejnovější příspěvek 20. 12., počet členů ponechán 5,2 tis., strukturovaný údaj 5 000 je zaokrouhlený), facebookové stránky přihlášeně jako Pečky Bot v prohlížeči: úplně ověřeno 9 stránek (7 denních, NAŠE PEČKY a ZŠ Pečky), u SŽM Pečky jen příspěvky a počet. Od 9:17 Facebook účet Pečky Bot dočasně zablokoval („postupovali jste příliš rychle“); blokace trvala i při posledním ověření ve 12:11, takže události a fotky SŽM a celé stránky Spolek rodičů ZŠ, MC Pramínek, AFK Pečky, Volejbal Pečky a Pečecký okrašlovací spolek se nepodařilo ověřit a mezery nejsou zapsané jako provedené kontroly. Události Pečeckých služeb, Siňority a ZŠ Pečky se opět nevykreslily (záložka v nabídce chybí). Nové akce pro Kalendář: žádné nalezeny v ověřené části (projito 10 z 16 účtů po lhůtě, z toho 9 úplně); jediný nový příspěvek v období je vánoční přání ZŠ Pečky z 18. 12., ve skupině dále Betlémské světlo k vyzvednutí 20. 12. dopoledne u sv. Václava a u Evangelíků (bez uvedeného pořadatele, nezapsáno) a plakáty akcí mimo Pečky a Velké Chvalovice (Křešetice 25. 12., Milčice 27. 12.). Změny provozu: žádné nové v ověřené části. Aktuality města (2 ze 2 stran, 9 položek, nejnovější nález klíčů 17. 12.) a kalendář města (výstava betlémů a Muzikálový koktejl): beze změny, položky odpovídají zapsaným akcím. Počty a data (`content/owebu.html`): Siňorita 624 sledujících, poslední příspěvek ZŠ Pečky 18. 12., skupiny Máme rádi Pečky 20. 12.; ostatní ověřené počty a data beze změny. Souběžný úplný běh téhož dne mezitím zapsal do `kalendar/nove-akce-stav.json` kontroly všech 16 účtů po lhůtě, takže po lhůtě není žádný zdroj; tento běh stavový soubor nepřepisoval. `README.md`: řádek O webu.

20. prosince 2026 (Na oběd, hlavní běh v 11:00, pilot Muse, NEÚPLNÉ). Kontrola na Facebooku přihlášeně jako Pečky Bot: U Marka ověřeno úplně — dnešní menu ani oznámení nemá, nejnovější lístek v archivu fotek je z 19. 12. 2026 (zveřejněn 19. 12. v 9:49), `checked` 20. 12. 2026. Siňorita a Hostinec U Stříkačky: archiv fotek se kvůli dočasnému facebookovému rate-limitu („Použití této funkce vám bylo dočasně zablokováno“) ani po opakovaném čekání nenačetl, dnešní menu se u nich tedy nepodařilo ověřit a nelze z toho usuzovat, že neexistuje; na hlavních záložkách stránek žádný příspěvek z 20. ani 19. 12. ani dnešní oznámení vidět nebyly (nejnovější viditelné příspěvky Siňorita 17. 12. 16:31, U Stříkačky 11. 12.). Školní jídelna: neděle, dnešek se nevyžaduje; skript nové dny nepřidal (na webu 9 dní 17. 12. 2026 – 8. 1. 2027, archiv 61 dní, jídelníček na 21. 12. v archivu je). Na origin/main v době porovnání stejná data menu (U Marka 19. 12., Siňorita 18. 12., U Stříkačky 24. 11., `checked` 20. 12.), dnešní menu tam žádné není, rozdíly v přepisu tedy porovnat nešlo. Kontroly pokračují po 30 minutách do 14:00, účet Pečky Bot ale potřebuje po rate-limitu klid. Řádek „Na oběd“ ve „Stav sekcí“ přepsán.

20. prosince 2026 (Nové akce ze sociálních sítí). Úplný běh, po lhůtě není žádný zdroj. Události ověřeny u všech facebookových účtů v O webu (u Pečeckých služeb, Siňority a ZŠ Pečky se záložka opět nevykreslila; Samer Kebab, Vinotéka, Western Saloon, Zabijačkové speciality, Hasiči, Wok, U Marka a školní jídelna ji nemají). Příspěvky a fotky přečteny u 16 účtů po lhůtě, ostatní účty (včetně Instagramu a YouTube) byly v lhůtě. Nové akce pro Kalendář: žádné (projito 16 účtů po lhůtě, události u všech). Vynechány akce mimo Pečky: adventní koncert v Kostelní Lhotě 20. 12. (sdílela knihovna) a koncert Turbo + Elán revival v Křeseticích. Změny provozu: žádné. Aktuality města (2 strany) a kalendář na pecky.cz: beze změny. Sportovní hala: odebrána rezervace AFK Pečky U8 21. 12. 17:30, která ze systému zmizela (`kalendar/sportovni-hala.json`, přegenerován kalendář, Google Kalendář synchronizován). `kalendar/nove-akce-stav.json`: nová data kontrol a značky fotek; `README.md`: řádek Kalendář.

20. prosince 2026 (kontrola Jednání). Bez nového jednání, zápisu či videa: na usneseni.cz má RM 46/2026 (21. 12.) zatím jen Pozvánku, ostatní jednání odpovídají archivu. Přepisy: zkontrolováno, beze změny. Termíny 30 otevřených usnesení ověřeny, 0 změn (`usneseni/terminy-stazene.json`). Docházka, Kalendář, Pozemky, Prostory a Tělocvična: zkontrolováno, beze změny. `README.md`: datum kontroly řádku Jednání.

20. prosince 2026 (Svoz odpadů 2027). Doplněno 187 termínů roku 2027 podle harmonogramu v Pečeckých novinách 12/2026, s. 16 (`kalendar/svoz-odpadu.json`, nově `meta.years` a doklad pro každý rok; samostatné PDF na pecky.cz nebylo). `extract-svoz-odpadu.py` umí číst mřížku z otočené stránky (`--mrizka`) a přepisuje jen zadaný rok. `generate-svoz-obrazky.py` dělá obrázky pro každý rok, stránka `/kalendar/svoz.html` ukazuje 2027 a sbalený rok 2026. Nový zdroj v `sources.json`, doplněn `kalendar/README.md`, přegenerován kalendář. Google Kalendář z pracovní větve synchronizován nebyl.

20. prosince 2026 (denní běh Na oběd). Bez nového menu: U Marka (nejnovější lístek 19. 12.), Siňorita (18. 12.) a U Stříkačky (24. 11.) nemají lístek na neděli ani dnešní oznámení, označeny jako zkontrolované (`naobed/menu.json`). Školní jídelna už má jídelníček na 21. 12. `README.md`: datum kontroly řádku Na oběd.

20. prosince 2026 (Na oběd, opakovaná kontrola v 8:30, pilot Muse). U Marka, Siňorita ani Hostinec U Stříkačky zatím nemají dnešní menu ani dnešní oznámení (kontrola archivu fotek i posledních příspěvků na Facebooku přihlášeně jako Pečky Bot; nejnovější lístky z 19. 12., 18. 12. a 24. 11.), `checked` 20. 12. 2026 v `naobed/menu.json`; na origin/main stejná data menu, jen `checked` 19. 12. Kontroly pokračují po 30 minutách do 14:00. Řádek „Na oběd“ ve „Stav sekcí“ přepsán (datum kontroly).

19. prosince 2026 (týdenní kontrola, večerní běh). Jednání: ZM 10/2026 (16. 12.) doplněn zápis, 12 usnesení, prezence se změnami, dva nepřijaté protinávrhy, jmenovité hlasování, odkaz na MP3 a `audio_offset` 0 (`jednani/pecky-jednani.json`, `jednani/archive/`); shrnutí přepsáno podle zápisu, z `jednani/k-overeni.md` odstraněn vyřešený údaj o Dodatku č. 3; `jednani/absence.json`, termíny usnesení (`usneseni/terminy*.json`) a Google kalendář aktualizovány. Komise, výbory, školská rada, Prostory a Pozemky: zkontrolováno, beze změny. Tělocvična (`content/telocvicna.html`): Dodatek č. 3 ověřen zápisem, přidán článek z Pečeckých novin 12/2026. Pečecké noviny: nové číslo 12/2026 (vyšlo 14. 12.; `noviny/pecky-noviny.json`, `noviny/img/`, `noviny/pages/`, `content/zpravodaj.html`), článek o 9. zasedání v `noviny/zastupitelstvo.json`; tiráž beze změny. Kalendář: z plakátu na s. 13 přidáno 12 přednášek letního semestru Virtuální univerzity třetího věku (`kalendar/akce.json`). Harmonogram svozu odpadu 2027 (s. 16) do Kalendáře nezapsán. Úřední deska: 2 nové dokumenty (`o-webu/uredni-deska-monitoring/2026.txt`, `prilohy-2026.txt`). Monitoring Facebooku: prosinec 16 příspěvků (1 nový). Zakázky: 195 výsledků jako 14. 12., beze změny. Pečecké služby: beze změny. Smlouvy: přeskočeno, konektor Hlídače státu není v běhu připojený. Sociální sítě a nové akce: provedeny dřívějšími běhy z téhož dne.

19. prosince 2026 (Nové akce ze sociálních sítí, denní běh Claude). Doplnění k dnešnímu běhu Muse, který proběhl souběžně: po lhůtě bylo na začátku 28 zdrojů (8 denních facebookových účtů a 4 instagramové účty), po tomto běhu žádný. Projito 12 z 54 účtů ve stavovém souboru, ostatní jsou v lhůtě. Nové akce pro Kalendář: žádné další (turnaj v Milčicích 27. 12. zůstává nezapsaný jako akce mimo Pečky a Velké Chvalovice). U Muzikálového koktejlu 13. 2. 2027 přidán jako první doklad oznámení na pecky.cz ze 30. 11. (`kalendar/akce.json`). Změny provozu: žádné nové. Aktuality města (2 ze 2 stran) a kalendář města: bez nových akcí. Pečecké služby a Siňorita záložku Události nemají; fotky skupiny Máme rádi Pečky prošly (`kalendar/nove-akce-stav.json`). Sportovní hala (14. 12. – 19. 3.): zkontrolováno, beze změny (`kalendar/sportovni-hala.json`: jen datum stažení). `README.md`: řádek Kalendář.

19. prosince 2026 (denní běh Na oběd). U Marka: zapsáno denní menu na 19. 12. 2026 (`naobed/data/u-marka-pecky/2026-12.json`, `naobed/menu.json`). Siňorita (nejnovější lístek 18. 12.) a U Stříkačky (nejnovější lístek 24. 11.) bez nového menu a bez dnešního oznámení, označeny jako zkontrolované. Školní jídelna už má jídelníček na 21. 12. Řádek „Na oběd“ ve „Stav sekcí“ přepsán.

19. prosince 2026 (Na oběd, hlavní běh v 11:00, pilot Muse). U Marka: menu na 19. 12. 2026 už zapsáno z opakované kontroly v 10:00; na origin/main v době porovnání dnešní menu stále chybělo (poslední 18. 12.), rozdíl v přepisu tedy porovnat nešlo. Siňorita a Hostinec U Stříkačky: ani v 11:00 dnešní menu ani oznámení o zavření/nevaření v archivu fotek ani v posledních příspěvcích na Facebooku nenalezeno, kontrola přihlášeně jako Pečky Bot (nejnovější lístky 18. 12. a 24. 11.), `checked` zůstává 19. 12. 2026, kontroly pokračují po 30 minutách do 14:00. Školní jídelna: sobota, dnešek se nevyžaduje; skript nové dny nepřidal (na webu 9 dní 17. 12. 2026 – 8. 1. 2027, archiv 61 dní).

19. prosince 2026 (Na oběd, opakovaná kontrola v 10:00, pilot Muse). U Marka: denní menu na 19. 12. 2026 zveřejněné v 9:49 přepsáno ze zvětšené fotky lístku přihlášeně jako Pečky Bot (`naobed/data/u-marka-pecky/2026-12.json`, `naobed/menu.json`); na origin/main v době porovnání dnešní menu U Marka ještě chybělo (poslední z 18. 12.), přepis tedy porovnat nešlo. Siňorita a U Stříkačky bez dnešního menu i oznámení (nejnovější lístky z 18. 12., resp. 24. 11.), `checked` 19. 12. 2026. Řádek „Na oběd“ ve „Stav sekcí“ přepsán a posunut nahoru.

19. prosince 2026 (Nové akce ze sociálních sítí a kontrola počtů, pilot Muse, NEÚPLNÉ). Projito 12 účtů po lhůtě z 54 ve stavovém souboru (7 denních facebookových stránek a skupina Máme rádi Pečky přihlášeně jako Pečky Bot, 4 instagramové účty s třídenní lhůtou strukturovaně; ostatní v lhůtě). Nové akce pro Kalendář (`kalendar/akce.json`) z plakátu „Vánoční kultura v Pečkách“ na Facebooku Města z 18. 12.: Vánoční koncert v kostele sv. Václava 20. 12. 17:00 (sbor Cantare a žáci ZUŠ) a Divadlo pro dospělé – Dámská šatna 26. 12. 19:30 v Kulturním středisku; u Vánočního koncertu TELEGRAF + ROXOR 27. 12. doplněno vstupné 200 Kč a doklad. Adventní koncert v Kostelní Lhotě 20. 12., Vánoční besídka v Červených Pečkách 19. 12. a Vánoční turnaj v ping-pongu v Milčicích 27. 12. nezapsány (mimo Pečky a Velké Chvalovice). Knihovna 17. 12. oznámila letní semestr Virtuální univerzity třetího věku (výuka 11. 2. – 22. 4. 2027, přihlášky do 11. 2. 2027), bez konkrétních dnů přednášek se do Kalendáře nezapsal. Změny provozu: žádné nové; uzavření knihovny 24. 12. – 3. 1. už v Kalendáři je. Aktuality města (2 ze 2 stran, 9 položek, nejnovější 17. 12.) a kalendář města (budoucí jen výstava betlémů a Muzikálový koktejl 13. 2. 2027): beze změny. Počty a data (`content/owebu.html`): TJ Sokol 250 sledujících, AFK Pečky na Instagramu 366, poslední příspěvek skupina Máme rádi Pečky 19. 12. (počet členů ponechán 5,2 tis., strukturovaný údaj je zaokrouhlený), knihovna 18. 12., Siňorita 17. 12. Mezery: záložka Události se ani přihlášeně nevykreslila u Pečeckých služeb a Siňority; média skupiny Máme rádi Pečky nelze spolehlivě oddělit od staré značky fotek (značka obnovena na první dlaždici, datum kontroly fotek ponecháno 17. 12.); po lhůtě tak zůstávají 3 zdroje a mezery nejsou zapsané jako provedené kontroly (`kalendar/nove-akce-stav.json`). `kalendar/udalosti.json`, `kalendar.ics`, `posledni-pridane.json` přegenerovány, Google synchronizace přeskočena (chybí klíč); `README.md`: řádky O webu a Kalendář.

18. prosince 2026 (Nové akce ze sociálních sítí, NEÚPLNÉ). Projito 8 denních FB účtů (Města Pečky, KS, knihovna, Pečecké služby, Siňorita, TJ Sokol, VZ centrum, skupina Máme rádi Pečky): události (kromě Pečeckých služeb, kde se záložka nenačetla), příspěvky a fotky u KS, města, knihovny a Pečeckých služeb; Siňorita, TJ Sokol, VZ centrum a skupina bez fotek. Aktuality města: jen strana 1 z 2. Sportovní hala nezkontrolována. Nové akce žádné (přehled „Kam za kulturou“, zrušené Divadlo pro dospělé, uzavření knihovny a výstava betlémů už v Kalendáři jsou). Stavový soubor `kalendar/nove-akce-stav.json` nepřepsán, příští běh začne od stejných nejstarších zdrojů.

18. prosince 2026 (denní běh Na oběd). U Marka a Siňorita: zapsáno denní menu na 18. 12. 2026 (`naobed/data/*/2026-12.json`, `naobed/menu.json`); U Stříkačky bez nového menu (nejnovější lístek 24. 11., žádné dnešní oznámení), označeno jako zkontrolované; školní jídelna už měla dnešek. Řádek „Na oběd“ ve „Stav sekcí“ přepsán.

18. prosince 2026 (Na oběd, hlavní běh v 11:00, pilot Muse). U Marka: menu na 18. 12. 2026 už zapsáno z kontroly v 8:30; na origin/main v době porovnání dnešní menu stále chybělo (poslední 17. 12.), rozdíl v přepisu tedy porovnat nešlo. Siňorita a Hostinec U Stříkačky: ani v 11:00 dnešní menu ani oznámení o zavření/nevaření v archivu fotek ani v načtené části příspěvků na Facebooku nenalezeno (nejnovější lístky 15. 12. a 24. 11.; timeline se nepřihlášeně dál nenačetla, čistě textové oznámení níže nelze zcela vyloučit), `checked` zůstává 18. 12. 2026, kontroly pokračují po 30 minutách do 14:00. Školní jídelna: dnešek (18. 12.) v archivu byl, skript nové dny nepřidal.

18. prosince 2026 (Na oběd, Siňorita doplněna po upozornění uživatele). Siňorita zveřejnila menu na pátek 18. 12. 2026 už ve čtvrtek 17. 12. v 16:31; opakované kontroly pilotu ho nenašly, protože archiv fotek bez přihlášení ukazoval jako nejnovější lístek z 15. 12. První přepis Muse byl chybný (menu a ceny); správný přepis mezitím zapsala stávající rutina na main a Muse ho po ověření fotky převzal. Menu na 16. a 17. 12. Siňorita nezveřejnila.

18. prosince 2026 (Insta šablony, směr swipe gest). Ve všech insta kartách se stránkováním (Kalendář, Jednání, Usnesení) je otočený směr swipe gesta na mobilu: doprava nově stránkuje vpřed (další den, starší jednání, další usnesení), doleva zpět. Pečecké noviny Insta swipe stránkování nemají.

18. prosince 2026 (Jednání Insta, žlutý blok bez zápisu). Karta v `jednani/insta.html` nově ukazuje žlutý blok „Zápis zatím není k dispozici“ stejně jako karta na Domů, a to u jednání, které už proběhlo (nebo je dnes) a zatím nemá zápis (`zapis` v `jednani/insta.json`); u pozvánky na budoucí jednání a u jednání se zápisem se nezobrazuje. Platí pro oba formáty 3:4 i 9:16 včetně exportu PNG.

18. prosince 2026 (Na oběd, opakovaná kontrola v 8:30, pilot Muse). U Marka: denní menu na 18. 12. 2026 zapsáno do `naobed/data/u-marka-pecky/2026-12.json` a `naobed/menu.json`; na origin/main v době porovnání dnešní menu chybělo. Siňorita a Hostinec U Stříkačky zatím bez dnešního menu i oznámení, kontroly pokračují.

18. prosince 2026 (Nové akce ze sociálních sítí, denní běh Muse, pilot). NEÚPLNÉ: po lhůtě bylo 8 denních účtů z 54 ve stavovém souboru (ostatní v lhůtě po kontrole 17. 12.), projito 8 z 8, ale 6 zdrojů zůstává po lhůtě — příspěvky Města Pečky a knihovny (prohlížeč bez přihlášení načetl jen nejnovější příspěvek, další se nenačetly), Události Pečeckých služeb a Siňority (záložka se nevykreslila), příspěvky Siňority (čelo výpisu ukazovalo 7. 12., ačkoli menu z 15. 12. existuje) a fotky skupiny Máme rádi Pečky (značku se nepodařilo ohraničit). Nové akce: žádné nové (projito 8 z 8 denních účtů); k výstavě betlémů doplněny otevírací dny 27., 28. a 31. 12. 13:00–17:00 podle příspěvku Města z 18. 12. (`kalendar/akce.json`, doklad plakát Vánoční kultura). Knihovna 17. 12. oznámila letní semestr Virtuální univerzity třetího věku (přihlášky do 31. 1. 2027), bez konkrétního dne přednášek se do Kalendáře nezapsal. Změny provozu: žádné nové; odstávka vody 17. 12. už proběhla. Aktuality města (2 ze 2 stran, 11 položek) a kalendář města: beze změny, položky odpovídají zapsaným akcím. `content/owebu.html`: počty a data denních účtů (Pečecké služby 822, TJ Sokol 248 sledujících; poslední příspěvek Město a skupina 18. 12., knihovna 17. 12., Vzdělávací centrum 16. 12.). `kalendar/nove-akce-stav.json`: data kontrol a značky fotek; `kalendar/udalosti.json`, `kalendar.ics`, `posledni-pridane.json` přegenerovány, Google synchronizace přeskočena (chybí klíč); `README.md`: řádky O webu a Kalendář.

17. prosince 2026 (Monitoring Facebooku města, ruční běh). Prosinec 2026 stažen znovu: 15 příspěvků, z toho 7 nových (dva z nich z 9. a 10. 12. v běhu ze 14. 12. chyběly), u 8 starších obnoveny počty reakcí, komentářů a sdílení. `content/fbmonitoring.html` přegenerován, `scripts/build.py`: `lastmod` Monitoringu; `voda/havarie-odstavky-vody.json`: k odstávce 17. 12. přidán příspěvek z Facebooku jako další zdroj, počet událostí se nemění (`voda/README.md`: 77 zdrojů). `README.md`: řádek O webu; `o-webu/facebook-monitoring/README.md`: stav měsíce.

17. prosince 2026 (kontrola Jednání). RM 45/2026 (14. 12.): doplněn zápis a 14 usnesení do `jednani/pecky-jednani.json` i do archivu; přítomno 6 ze 7 radních, délka 2 h 25 min. Časy jednotlivých bodů zveřejněný zápis neuvádí. Přibyla pozvánka RM 46/2026 (21. 12., 13 bodů). ZM 10/2026 (16. 12.) zatím nemá zápis; přibyl odkaz na záznam, časy 19 bodů podle kapitol videa, přepis (`jednani/prepisy/`, 18 oprav, 5 míst k ověření) a jeho rozdělení na 18 bodů; bod 19 nemá vlastní text. Audio k ZM 10/2026 zatím není. Shrnutí: přepsáno RM 45/2026 podle zápisu, nové RM 46/2026 z pozvánky. Tělocvična: Dodatek č. 3 podle zápisu RM 45/2026 a podle záznamu ZM 10/2026, výsledek k ověření v `jednani/k-overeni.md`. Usnesení: termíny nových usnesení a data ukončení u 9 starších. Kalendář a Google kalendář: přidána RM 46/2026, upravena RM 45/2026. `jednani/absence.json` a odkazy na parcely přepočítány. Pozemky a Prostory zkontrolovány, beze změny. Voda: noční měření úniků z RM 45/2026 je jen ve shrnutí, sekce beze změny. Na úřední desce přibylo 17. 12. oznámení k úpravě provozu v ulici P. Bezruče; do monitoringu úřední desky v tomto běhu nezapsáno.

17. prosince 2026 (Nové akce ze sociálních sítí, denní běh). Projito 54 z 54 účtů ve stavovém souboru: fotky a Události u facebookových stránek a skupin (kde záložka existuje), příspěvky u denně a třídenně sledovaných účtů, 8 profilů na Instagramu a YouTube města; texty příspěvků ostatních týdenních facebookových účtů se nečetly, jsou v lhůtě (kontrola 16. 12.). 2 odkazy na weby (FitPečky rezervace, tsld.cz) nejsou sociální sítě. Nové akce pro Kalendář (`kalendar/akce.json`): zapisování stavů vodoměrů 18.–31. 12. (Pečecké služby), Knihovna uzavřena 24. 12. – 3. 1. (plakát knihovny; dopolední běh ji jen zmínil v deníku) a Turnaj v prší 23. 1. 2027 ve 14:00 (Hospoda na Hřišti). Zrušené nebo změněné akce: žádné nové. Aktuality města (2 ze 2 stran) a kalendář města (3 položky): beze změny; odstávku vody Kalendář nevede. Mezery: Události Pečeckých služeb, Siňority a ZŠ Pečky se nevykreslily. Sportovní hala (14. 12. – 17. 3.): zkontrolováno, beze změny (`kalendar/sportovni-hala.json`: jen datum stažení). `kalendar/udalosti.json`, `kalendar.ics`, `posledni-pridane.json`: přegenerovány, v Google Kalendáři založeny 3 události; `kalendar/nove-akce-stav.json`: data kontrol, značky fotek a oprava značky Vzdělávacího centra; `README.md`: řádek Kalendář.

17. prosince 2026 (Na oběd, denní běh). U Marka: přepsáno denní menu na 17. 12. (`naobed/data/u-marka-pecky/2026-12.json`, `naobed/menu.json`). Siňorita (nejnovější lístek 15. 12.) a U Stříkačky (24. 11.) bez dnešního menu i bez oznámení, v `menu.json` jen datum kontroly. Školní jídelna už 17. 12. v archivu měla. `README.md`: řádek Na oběd. Před pushem sloučeno s `origin/main`, kde Muse mezitím zapsal totéž menu U Marka; ponechán přepis s poznámkou o výdeji.

17. prosince 2026 (Na oběd, hlavní běh v 11:00, pilot Muse). U Marka: menu na 17. 12. 2026 už zapsáno z kontroly v 9:30 a je i na origin/main, bez rozdílu. Siňorita a Hostinec U Stříkačky: ani v 11:00 dnešní menu ani oznámení o zavření/nevaření na Facebooku nenalezeno, `checked` zůstává 17. 12. 2026, kontroly pokračují po 30 minutách do 14:00. Školní jídelna: dnešek (17. 12.) v archivu byl, skript doplnil dny 21.–22. 12. 2026 a 4.–8. 1. 2027 (`naobed/data/skolni-jidelna-pecky/2026-12.json`, nový `2027-01.json`).

17. prosince 2026 (Nové akce ze sociálních sítí, pilot Muse, NEÚPLNÉ). Projito 16 z 54 účtů po lhůtě (7 denních facebookových stránek, skupina Máme rádi Pečky strukturovaně, 8 účtů s třídenní lhůtou; Instagram po lhůtě nebyl) a Aktuality města (9 položek). Nové akce pro Kalendář: žádné nalezeny (projito 16 z 54) — Muzikálový koktejl 13. 2. 2027 v Kulturním domě Pečky už v `kalendar/akce.json` je (záznam z 12. 11. 2026), duplicita nezaložena. Změny provozu: Městská knihovna uzavřena 24. 12. 2026 – 3. 1. 2027 a odstávka pitné vody 17. 12. 2026 v Pečkách-severu; pro uzavření knihovny Kalendář nemá soubor a veřejný zdroj odstávky se nepodařilo ověřit, proto ani jedno nezapsáno do dat, jen uvedeno zde. Aktuality města: projito 9 položek, promítnutí žádné nad rámec výše uvedeného. Mezery (prohlížeč nebyl přihlášený jako Pečky Bot): Události Pečeckých služeb a Siňority se nevykreslily, fotky Pečeckých služeb, Siňority a skupiny nešly porovnat, starší příspěvky Města a knihovny se nenačetly; mezery nejsou zapsané jako provedené kontroly (`kalendar/nove-akce-stav.json`), po lhůtě tak zůstává 7 zdrojů.

17. prosince 2026 (Na oběd, opakovaná kontrola v 9:30, pilot Muse). U Marka: denní menu na 17. 12. 2026 zapsáno do `naobed/data/u-marka-pecky/2026-12.json` a `naobed/menu.json`; na origin/main v době porovnání menu chybělo. Siňorita a Hostinec U Stříkačky zatím bez dnešního menu i oznámení, kontroly pokračují.

17. prosince 2026 (Na oběd, opakovaná kontrola v 8:30, pilot Muse). U Marka, Siňorita ani Hostinec U Stříkačky zatím nemají denní menu na 17. 12. 2026 ani dnešní oznámení (nejnovější lístky 16. 12., 15. 12. a 24. 11.); u všech tří označena kontrola (`checked` v `naobed/menu.json`). Na origin/main v době porovnání dnešní menu ani oznámení rovněž chybělo.

16. prosince 2026 (Voda, havárie a odstávky, na upozornění uživatele). Do `voda/havarie-odstavky-vody.json` přibyly dvě události: omezení 16. 12. (Pečecké služby hlásí zvýšenou spotřebu vody a možný větší únik) a havarijní odstávka 17. 12. 8:00–12:00 v části Peček – sever; data sahají do 17. 12. 2026. `content/voda.html`: počet havárií a odstávek za rok 2026 v úvodu opraven na 19 (dosud 16 do 23. 10.; stejně jako v grafu bez omezení). `voda/README.md`: rozsah a počty; `README.md`: řádek Voda. Odpolední běh nových akcí odstávku jen zmínil ve shrnutí a do sekce Voda ji nezapsal.

16. prosince 2026 (Nové akce ze sociálních sítí, ruční spuštění odpoledne). Po lhůtě nebyl žádný zdroj, přesto projity všechny sociální účty: 54 z 54 ve stavovém souboru (Události u facebookových stránek a skupin, příspěvky u všech, značky fotek na Facebooku, 8 profilů na Instagramu, YouTube města); 2 odkazy na weby (FitPečky rezervace, tsld.cz) nejsou sociální sítě. Nové akce pro Kalendář žádné nalezeny (projito 54 z 54); jediná nadcházející událost, výstava kolejišť SŽM 29.–30. 12., už v Kalendáři je. K Betlémskému světlu 20. 12. doplněno vystoupení žáků ZUŠ Pečky 14:40–15:55 a doklad (`kalendar/akce.json`). Přenos baletu Louskáček 19. 12. v kině Sokol Nymburk nezapsán (mimo Pečky). Změny provozu pro Kalendář žádné; odstávka pitné vody 17. 12. 8:00–12:00 v části Peček – sever (Aktuality města) nezapsána, Kalendář odstávky nevede. Aktuality města (2 ze 2 stran): kromě toho beze změny. Sportovní hala (14. 12. – 21. 3.): zkontrolováno, beze změny (uzavření haly o svátcích už Kalendář vede). `kalendar/udalosti.json`, `kalendar.ics`: přegenerovány, v Google Kalendáři upravena 1 událost; `kalendar/nove-akce-stav.json`: data kontrol a značky fotek; `README.md`: řádek Kalendář.
16. prosince 2026 (Jednání a Usnesení pro sociální sítě, oprava exportu). Ve staženém PNG z `jednani/insta.html` se datum překrývalo s číslem jednání: text se v SVG exportu zalomí podle jiných metrik písma než na stránce a pevné výšky zkopírované z computed stylů pak způsobí překryv řádků. Export (`jiFramePng()` v `content/jednani-insta.html` i `content/usneseni-insta.html`, stejný postup) nově u textových bloků klonu ruší pevnou výšku (a u titulku, podtitulku a patičky i šířku), takže se layout přepočítá podle skutečného zalomení.

16. prosince 2026 (Nové akce ze sociálních sítí, denní běh). Po lhůtě bylo 8 zdrojů, všechny dočteny (příspěvky Města, Pečeckých služeb, Siňority a TJ Sokol, fotky Pečeckých služeb a skupiny Máme rádi Pečky, Události Pečeckých služeb a Siňority); Události ověřeny i u ostatních facebookových stránek a skupin (u Wok, U Marka a školní jídelny platí dřívější zjištění, že záložku nemají). Po běhu není po lhůtě žádný zdroj; příspěvky a fotky účtů v lhůtě se znovu nečetly. Nové akce pro Kalendář žádné nalezeny (projito 8 z 8 zdrojů po lhůtě; jediná nadcházející událost, výstava kolejišť SŽM 29.–30. 12., už v Kalendáři je). Stránky Pečeckých služeb, Siňority, ZŠ Pečky, Samer Kebabu, Vinotéky, Western Saloonu a Zabijačkových specialit záložku Události nemají. Změny provozu: žádné pro Kalendář; Pečecké služby oznámily zapisování vodoměrů (18.–31. 12., ve Velkých Chvalovicích 19.–20. 12.) a únik vody. Aktuality města (2 ze 2 stran): beze změny. Sportovní hala (`kalendar/sportovni-hala.json`): přibyl basketbal žen (15. 12., 5. 1., 7. 1., 12. 1., 14. 1., 13. 3.), AFK Pečky 16. 12. a 19. 12., zmizel Basket U14 16. 12., basketbal 22. 12. posunut na 17.30–19.30, AFK Pečky 21. 12. nově potvrzeno; uzavření haly 24. 12. – 1. 1. už Kalendář vede. `kalendar/udalosti.json`, `kalendar.ics`: přegenerovány; `kalendar/nove-akce-stav.json`: data kontrol.

16. prosince 2026 (Na oběd, denní běh). U Marka: nové denní menu na 16. 12. 2026 (`naobed/data/u-marka-pecky/2026-12.json`, `naobed/menu.json`). Siňorita: bez nového menu (nejnovější lístek 15. 12.), `checked` nastaveno. Hostinec U Stříkačky: bez nového menu (poslední lístek 24. 11., nejnovější příspěvek je plakát z 11. 12.), `checked` nastaveno. Školní jídelna: archiv už 16. 12. obsahoval (přeskočeno).

16. prosince 2026 (Insta šablony, úprava na žádost). Ve všech čtyřech šablonách pro sociální sítě (Kalendář, Jednání, Pečecké noviny, Usnesení) zrušeny formáty 1:1 a 4:5; zůstávají jen 3:4 (1080 × 1440) a 9:16 (1080 × 1920). Výchozí formát je u Kalendáře dál 9:16, u Jednání, Novin a Usnesení nově 3:4 místo dosavadního 4:5.

16. prosince 2026 (Jednání pro sociální sítě, úprava na žádost). Karta jednání ve formátu 3:4 (`content/jednani-insta.html`) už nemá bílý rámeček ani zaoblené rohy, barva karty sahá až ke kraji obrázku jako u formátu 9:16; formáty 1:1, 4:5 a 9:16 beze změny.

16. prosince 2026 (Nové akce ze sociálních sítí a kontrola počtů, pilot Muse, NEÚPLNÉ). Projito 8 z 54 účtů sjednoceného rejstříku (všechny denně sledované, ostatní nebyly po lhůtě): skupina Máme rádi Pečky strukturovaně, 7 facebookových stránek přes prohlížeč. Nové akce pro Kalendář žádné nalezeny (projito 8 z 54). K již zrušenému Divadlu pro dospělé 18. 12. doplněn doklad z Aktualit města z 15. 12. (`kalendar/akce.json`). Změny provozu: Pečecké služby 16. 12. oznámily únik vody v obci a zapisování stavu vodoměrů (náhradní hlášení do 5. 1. 2027, totéž Město Pečky 15. 12.) — pro takovou změnu Kalendář nemá soubor, proto nezapsáno; plakát vánoční otevírací doby boulderingové stěny v médiích skupiny (24. a 31. 12. zkráceně, 25. 12. a 1. 1. zavřeno) bez jednoznačně čitelné provozovny, nezapsáno. Aktuality města (2 ze 2 stran) a kalendář města: kromě zrušení Divadla beze změny, budoucí položky už v Kalendáři jsou. Počty a data poslední aktivity (`content/owebu.html`): TJ Sokol 246 sledujících a poslední příspěvek 15. 12., Městská knihovna 485, Město Pečky poslední příspěvek 15. 12., Pečecké služby a skupina Máme rádi Pečky 16. 12. (skupina ponecháno 5,2 tis. členů, strukturovaný údaj je zaokrouhlený). Mezery (prohlížeč nebyl přihlášený jako Pečky Bot, pro facebook.com není uložené přihlášení): časové osy Města, Pečeckých služeb, TJ Sokol a Siňority se nenačetly pod první příspěvek, Události Pečeckých služeb a Siňority se nevykreslily, fotky Pečeckých služeb a média skupiny bez ověřitelného data přidání; po lhůtě tak zůstává 8 zdrojů a mezery nejsou zapsané jako provedené kontroly (`kalendar/nove-akce-stav.json`).

16. prosince 2026 (Na oběd, opakovaná kontrola v 9:30, pilot Muse). U Marka: denní menu na 16. 12. 2026 zapsáno do `naobed/data/u-marka-pecky/2026-12.json` a `naobed/menu.json`; na origin/main v době porovnání menu chybělo. Siňorita a Hostinec U Stříkačky zatím bez dnešního menu i oznámení, kontroly pokračují.

16. prosince 2026 (Na oběd, opakovaná kontrola v 8:30, pilot Muse). U Marka, Siňorita ani Hostinec U Stříkačky zatím nemají denní menu na 16. 12. 2026 ani dnešní oznámení (nejnovější lístky 15. 12., 15. 12. a 24. 11.); u všech tří označena kontrola (`checked` v `naobed/menu.json`).

15. prosince 2026 (Nové akce ze sociálních sítí, denní běh; po lhůtě zbývalo 5 zdrojů). Dočteny Události Pečeckých služeb, Siňority a skupiny Máme rádi Pečky (u skupiny jen uplynulé události, žádná nadcházející; u Pečeckých služeb a Siňority se záložka Události opět nevykreslila — mezera) a fotky Pečeckých služeb a skupiny (první dlaždice shodná se značkou, beze změny). Nové akce pro Kalendář žádné nalezeny (projito 5 z 5 zdrojů po lhůtě, ostatní zdroje zkontrolovány dřívějšími běhy dne). Změny provozu žádné. Aktuality města (2 ze 2 stran): beze změny, Bookstart 15. 12., Muzikálový koktejl, koncerty ZUŠ, Betlémy i vánoční uzavření ParkHaly už v Kalendáři jsou. Sportovní hala: přeskočeno (rezervace čtené 14. 12. a znovu při dřívějším průchodu dne; rozsah do 31. 3. 2027 pokrývá 3 měsíce dopředu). `kalendar/nove-akce-stav.json`: data kontrol 3 účtů.

15. prosince 2026 (Nové akce ze sociálních sítí a kontrola počtů, pilot Muse). Projito 21 z 54 účtů sjednoceného rejstříku (8 Instagram a 5 facebookových skupin strukturovaně, 8 facebookových stránek přes prohlížeč; ostatní nebyly po lhůtě, kontrola 14. 12.). Nové akce pro Kalendář žádné nalezeny (projito 21 z 54). Divadlo pro dospělé 18. 12. označeno jako zrušené podle příspěvku Kulturního střediska ze 14. 12. 19:46 (nemoc v divadelním souboru), s dokladem a záznamem v `changes` (`kalendar/akce.json`). Změna provozu: TJ Sokol 14. 12. oznámil uzavření lanové dráhy v areálu z provozních důvodů bez data znovuotevření — pro takovou změnu Kalendář nemá soubor (výjimky vedou jen sběrný dvůr, zkoušku sirén a svoz), proto nezapsáno. Aktuality města (2 ze 2 stran) a kalendář města: beze změny, budoucí položky už v Kalendáři jsou. Počty a data poslední aktivity (`content/owebu.html`): TJ Sokol 240 sledujících a poslední příspěvek 14. 12., NAŠE PEČKY 565 členů, Pravoslavná obec 446 členů, Western Saloon (Instagram) 70 sledujících, Kulturní středisko poslední příspěvek 14. 12., Siňorita 15. 12.; Máme rádi Pečky ponecháno 5,2 tis. členů (strukturovaný údaj je zaokrouhlený). Lidovci Pečky (jen v `sources.json`) zkontrolováni a přidáni do stavového souboru. Mezery: záložka Události se nevykreslila u Pečeckých služeb a Siňority, u Pečeckých služeb ani detail nejnovější fotky; starší příspěvky Kulturního střediska a Lidovců se nenačetly. `kalendar/nove-akce-stav.json`: data kontrol a značky fotek projitých zdrojů, mezery jako provedené kontroly nezapsány.

15. prosince 2026 (kontrola jídelních lístků, Na oběd). U Marka a Siňorita: denní menu na 15. 12. 2026 (U Marka bez data na lístku, den určen podle data příspěvku), zapsáno do naobed/data/ a naobed/menu.json; U Stříkačky bez nového menu (nejnovější lístek 24. 11., oznámení nenalezeno), jen označena kontrola; školní jídelna už měla jídelníček na dnešek.

15. prosince 2026 (kontrola jednání). Na usneseni.cz nic nového: RM 45/2026 (14. 12.) a ZM 10/2026 (16. 12.) mají zatím jen Pozvánku; úřední deska sedí (pozvánka ZM 16. 12. 2026, příloha s odkazem na YouTube). YouTube playlist: bez nového videa, ZM 10/2026 „Nadcházející“, mezera za ZM 3/2026 trvá; přepisy: zkontrolováno, beze změny. `usneseni/terminy-stazene.json`, `terminy.json`: obnoveno 28 otevřených usnesení, 5 nově ukončeno 14. 12. 2026. `kalendar/*`: přegenerováno a synchronizováno s Google (32 operací, hlavně volejbalové tréninky). Pozemky, absence, Prostory, Tělocvična: zkontrolováno, beze změny.

14. prosince 2026 (Kalendář, oprava duplicity na žádost). Úterní volejbalové tréninky byly v Kalendáři dvakrát: záznam klubu z webu Volejbal Pečky i rezervace sportovní haly pod jiným názvem („Volejbal - žákyně“, „Volejbal Pečky - přípravka, minivolejbal“), protože generátor vynechával rezervaci jen při přesné shodě data a názvu. Generátor (`kalendar/scripts/update-kalendar.py`, funkce `vynech_duplicitni_rezervace()`) nově u kurzů vynechá i rezervaci se stejným datem, stejným časem začátku a podobným názvem (aspoň dvě společná slova bez diakritiky); u jednorázových akcí dál platí jen přesná shoda. Vynecháno 44 rezervací (22× žákyně 16:30, 22× přípravka 15:00, úterky 6. 10. 2026 – 30. 3. 2027), žádná jiná událost nezmizela. Úterní záznamy klubu v `kalendar/akce.json` (37 termínů) přejmenovány na „Volejbal žákyně — skupina 2+3 (Volejbal Pečky)“ podle stránky Tréninky (úterý v hale trénují skupiny 2 a 3 společně), s poznámkou, záznamem v `changes` a datem ověření dokladu 14. 12. 2026; páteční skupina 3 v Sokolovně beze změny. Pravidlo popsáno v `kalendar/README.md` („Duplicity“), řádek Kalendář v `README.md`. `kalendar/udalosti.json`, `kalendar.ics` a `posledni-pridane.json` přegenerovány. Google Kalendář přes konektor částečně: smazáno 30 ze 44 duplicitních rezervací (všech 22 žákyň 16:30 a 8 přípravky 15:00), pak konektor narazil na limit požadavků, takže zbývajících 14 rezervací přípravky a přejmenování 37 úterních klubových událostí na skupinu 2+3 zbývá — srovná je synchronizace po nasazení této změny, případně další běh přes konektor.

14. prosince 2026 (kontrola sociálních sítí, plánovaný běh). Přečteno 53 účtů (44 na Facebooku, 8 na Instagramu, YouTube města); 2 odkazy na weby bez čítače (FitPečky rezervace, tsld.cz) se nekontrolují. Počet sledujících se změnil u 20 účtů: Pravoslavná obec Dobřichov-Pečky 429 → 445 členů (+16), NAŠE PEČKY - komunita 559 → 564 (+5), Siňorita +4, ZŠ Pečky při ZŠ Kolín +3, Zabijačkové speciality 4,9 → 5 tis., Hasiči JPO II +2, Pečecké služby +2, o 1 přibyli Samer Kebab, Hospůdka na hřišti, U Stříkačky, Spolek rodičů ZŠ, ZŠ Pečky, TJ Sokol, Pečky srdcem, AFK Pečky na Instagramu, Pečky NEXT na Instagramu; o 1 ubylo Pramínku na Facebooku, Vzdělávacímu centru, skupině Lidé pro Pečky a YouTube města (109 → 108). Nová aktivita (datum posledního příspěvku se posunulo) u 23 účtů, např. Máme rádi Pečky a U Marka (14. 12.), ZŠ Pečky (14. 12.), Pečecká desítka (13. 12.), DC GLOW (11. 12., ověřeno na profilu: příspěvek z 11. 12.). Dlouhodobě bez příspěvku: Western Saloon na Facebooku (18. 12. 2024), Samer Kebab (27. 5. 2025), Hasiči JPO II (22. 5. 2026), Asia&Wok (datum nedostupné). Instagram streetpeopleofpecky (27. 8. 2026) a nejenkavarnauradu (8. 7. 2026) beze změny. YouTube: playlist bez nového videa (poslední před 2 týdny), datum zůstává 25. 11. 2026. Zhlédnutí záznamů ZM: 10 722 (+53), nejvíc ZM 6/2026 (997). `content/owebu.html`: čísla a data, snímek k 14. 12.; dva řádky přeřazeny (AFK Pečky na Instagramu před Volejbal Pečky, NAŠE PEČKY - komunita před DC GLOW). Nové akce pro Kalendář tenhle běh nehledal (samostatný skill, ten tentýž den proběhl třikrát). Změny samotné byly commitnuty souběžnou relací v a657545.

14. prosince 2026 (Kalendář, úprava na žádost). Sedm dětských hodin TJ Sokol Pečky 21. a 22. 12. (obě skupiny Rodiče a děti, Předškoláci, stolní tenis dětí a mládeže, Všestrannost nejstarších, Sportovní přípravka, Basketbal dětí) označeno jako zrušené: příspěvek Sokola ze 14. 12. uvádí, že vánoční hodiny dětí v tomto týdnu jsou poslední v letošním roce. Konkrétní hodiny příspěvek nejmenuje, o označení rozhodl uživatel. Dokladem je adresa profilu, ne přímý odkaz na příspěvek. Hodiny dospělých beze změny. `kalendar/akce.json`, generované soubory Kalendáře, Google Kalendář (7 událostí), `README.md` (řádek Kalendář).

14. prosince 2026 (Nové akce ze sociálních sítí, třetí průchod na žádost). Nové akce pro Kalendář žádné nalezeny (projito: fotky 16 denně a třídenně sledovaných facebookových účtů, Události 13 z nich, 4 profily na Instagramu, 3 dříve neotevřené fotky; týdenní účty prošel druhý průchod). Změny v Kalendáři žádné. K posouzení: TJ Sokol v dnešním příspěvku píše, že vánoční hodiny dětí v tomto týdnu jsou poslední v letošním roce, Kalendář ale má dětské hodiny Sokola i 21. a 22. 12.; příspěvek konkrétní hodiny nejmenuje, proto nezapsáno. Aktuality města (2 ze 2 stran) a Sportovní hala (14. 12. – 21. 3.): beze změny. Události se dál nevykreslily u Pečeckých služeb, Siňority a ZŠ Pečky. `kalendar/nove-akce-stav.json`: značky fotek 5 účtů.

14. prosince 2026 (Na oběd, ruční běh). Siňorita: nové denní menu na 14. 12. 2026 (`naobed/data/sinorita-pecky/2026-12.json`, `naobed/menu.json`). U Marka a školní jídelna už 14. 12. měly (přeskočeno). Hostinec U Stříkačky bez nového menu (poslední lístek 24. 11., nejnovější příspěvek je plakát z 11. 12.), `checked` nastaveno.

14. prosince 2026 (Monitoring Facebooku města). Prosinec obsahuje 8 příspěvků, nejnovější z 10. 12. 2026; na Facebooku v době kontroly novější nebyl. Zapsáno datum aktualizace (`scripts/build.py`), rozsah v `o-webu/facebook-monitoring/README.md` a řádek O webu. Pravidlo: Monitoring se stahuje při každé kontrole, i rozběhnutý měsíc (skill `DoPecek-update`).

14. prosince 2026 (Nové akce ze sociálních sítí, druhý průchod; po lhůtě nebyl žádný zdroj). Události ověřeny u všech facebookových účtů, příspěvky a fotky u účtů s týdenní lhůtou, 4 profily na Instagramu s týdenní lhůtou, YouTube města. Nové akce pro Kalendář žádné nalezeny (projito 49 z 53 sledovaných účtů, u části denně a třídenně sledovaných jen Události; zbylé 4 profily na Instagramu prošel ranní běh; obsah záložky Události se nevykreslil u Pečeckých služeb, Siňority a ZŠ Pečky): výstava železničních modelářů 29.–30. 12., šipkový turnaj 25. 12., oba silvestry už v Kalendáři jsou; Pohoda U Stříkačky 12. 12., předvánoční koncert 13. 12. a výstava ZUŠ 7.–11. 12. už proběhly; sbírka „Krabice od bot“ nemá termín. Změny provozu a zrušené akce žádné nalezeny. Aktuality města (2 ze 2 stran): beze změny. Sportovní hala (14. 12. – 21. 3.): beze změny. Nedočteno kvůli tomu, že Chrome přestal odpovídat: druhé ověření příspěvků a fotek části denně a třídenně sledovaných účtů (prošel je ranní běh); nové fotky U Marka, Zabijačkových specialit a skupiny Православна громада neotevřené. `kalendar/nove-akce-stav.json`: data kontrol a značky fotek.

14. prosince 2026 (týdenní kontrola). Jednání: RM 44/2026 (7. 12.) se zápisem a 11 usneseními, nově pozvánky RM 45/2026 (14. 12.) a ZM 10/2026 (16. 12.) s odkazem na živý přenos z úřední desky (`jednani/pecky-jednani.json`, `jednani/archive/`, tři shrnutí v `jednani/shrnuti/`); zdroj u bodů RM 44 neuvádí časy, takže je jen délka celého jednání. Termíny usnesení: 24 doplněných údajů (`usneseni/terminy*.json`). Výbory, komise, školská rada a YouTube přepisy beze změny. Tělocvična: tři řádky (`content/telocvicna.html`, `telocvicna/HISTORIE.md`). Prostory: UR-384-44/26 k vinotéce (`prostory/prostory.json`). Voda: schůzka se starostou Radimi (`voda/upravna.json`); aktuality Pečeckých služeb beze změny (nejnovější 3. 11. 2026). Úřední deska: 3 nové dokumenty s přílohami (`o-webu/uredni-deska-monitoring/`). Zakázky: P26V00007086, oprava komunikace Přátelství (`content/zakazky.html`, `zakazky/pecky-zakazky-ids.json`, `sources.json`). Zhlédnutí záznamů ZM: 10 722 (`content/youtube.html`). Pečecké noviny beze změny (archiv končí číslem 11/2026). Monitoring Facebooku beze změny. Smlouvy přeskočeny: konektor Hlídače státu nebyl připojený. Sociální sítě a nové akce do Kalendáře proběhly v samostatných souběžných relacích.

14. prosince 2026 (Nové akce ze sociálních sítí, ÚPLNÝ: prošly se všechny zdroje po lhůtě, tj. 16 účtů na Facebooku (události, příspěvky, fotky), 4 profily na Instagramu a příspěvky 2 účtů s týdenní lhůtou, celkem 22 z 53 sledovaných; ostatní nebyly po lhůtě). Nové akce pro Kalendář žádné nalezeny (projito 22 z 53). Existující akce „Betlémské světlo v Dobřichově“ 20. 12. dostala program a doklad podle samostatného plakátu Pramínku z 12. 12. (`kalendar/akce.json`). Turnaj DartsCup 9. 12. (plakát ve skupině Máme rádi Pečky) už proběhl, nezapsán; dražba Pospolu srdcem na Facebooku není akce s místem. Změny provozu a zrušené akce žádné nalezeny. Aktuality města (2 ze 2 stran): beze změny. Sportovní hala (7. 12. – 14. 3.): zmizel trénink AFK Pečky U6 14. 12., přibyly Fotbal Kostelní Lhota 19. 12. 10:00–11:30 a AFK Pečky-dorost 19. 12. 18:00–19:30, volejbal 27. 12. potvrzen (`kalendar/sportovni-hala.json`). `kalendar/udalosti.json`, `kalendar.ics` a `posledni-pridane.json` přegenerovány, Google Kalendář synchronizován (2 založeny, 2 upraveny, 1 smazána). Generátor dál hlásí tři možné duplicity v programu Pramínku (4. 10., 13. 11., 14. 12.), beze změny. Mezery: obsah záložky Události se nevykreslil u Pečeckých služeb, Siňority a ZŠ Pečky; rezervační systém FitPečky a `tsld.cz/adell` se neprocházely. `kalendar/nove-akce-stav.json`: data kontrol a značky fotek.

14. prosince 2026 (Na oběd, denní běh). U Marka: nové denní menu na 14. 12. 2026 (`naobed/data/u-marka-pecky/2026-12.json`). Siňorita: doplněn lístek na 11. 12. 2026 (`naobed/data/sinorita-pecky/2026-12.json`), lístek na 14. 12. v době běhu na Facebooku nebyl. Hostinec U Stříkačky: bez nového menu (poslední z 24. 11.), `checked` nastaveno. Školní jídelna: doplněny dny 14.–18. 12. (`naobed/data/skolni-jidelna-pecky/2026-12.json`). `naobed/menu.json` aktualizováno.

11. prosince 2026 (Na oběd, denní běh). U Marka: nové denní menu na 11. 12. 2026 (`naobed/data/u-marka-pecky/2026-12.json`, `naobed/menu.json`). Siňorita (poslední lístek 10. 12.) a Hostinec U Stříkačky (24. 11.) bez nového menu, `checked` nastaveno. Školní jídelna už měla 11. 12. (přeskočeno). Chrome: v prvním připojeném prohlížeči („Browser 2“) nešly screenshoty ani stahování, běh proběhl až přes druhý připojený prohlížeč.

10. prosince 2026 (PečkyBot: odkazy na stránky jednání). Indexy PečkyBota (`peckybot/index.json`, `peckybot/archiv/index.json`, dávky) odkazují na `/jednani/RRRR-MM-DD-typ/` místo `/jednani/#typ-RRRR-MM-DD` (`scripts/peckybot_sources.py`, `scripts/build_peckybot_index.py`); worker (`peckybot/worker/src/tools.ts`) skládá stejné adresy v nástrojích `jednani` a `cti_dokument`, testy upravené. Worker je potřeba nasadit zvlášť.

10. prosince 2026 (Nové akce ze sociálních sítí, ÚPLNÝ: projito 8 z 8 denně sledovaných účtů po lhůtě, události/příspěvky/fotky; Aktuality města 3 ze 3 stran; Sportovní hala 14 týdnů 7. 12. – 14. 3.). Nové akce žádné nalezeny (projito 8 z 8): Události všech účtů bez nadcházející akce; příspěvky bez nové akce nebo zrušení (Město Pečky sdílelo příspěvek Pečecké desítky 13. 3. 2027, akce už v Kalendáři; Siňorita nový obrázkový příspěvek a fotka, jen jídelní nabídka). Změny provozu žádné nové (ParkHala zavřena 24.–26. 12. a 31. 12.–1. 1. už zohledněno). Aktuality města beze změny oproti 9. 12. Sportovní hala: zkontrolováno, beze změny (170 rezervací 10. 12. – 14. 3. shodných se souborem); `meta.updated` 10. 12. `nove-akce-stav.json`: datum kontroly 10. 12. u všech 8 účtů, značka fotek Siňority přepsána.

10. prosince 2026 (skupina Máme rádi Pečky, ruční kontrola na žádost). Události skupiny: žádná nadcházející. V příspěvcích: Komunitní centrum Pramínek (9. 12., 22:29) ruší kvůli vysoké nemocnosti zítřejší Hrátky s batolátky → `kalendar/akce.json` záznam `kurz-2026-12-10-hratky-s-batolatky` dostal prefix „[ZRUŠENO!]“, poznámku a doklad; Google Kalendář upraven. Komunitní kavárna 13. 12. 14:00–17:00 už v Kalendáři je, beze změny.

9. prosince 2026 (Usnesení, Úkoly z usnesení a obrázek usnesení: rychlejší načítání). Tři stránky přestaly při otevření stahovat celý `jednani/pecky-jednani.json` (812 KB gzip) a berou jednání Rady a ZM z ročních souborů `usneseni/seznam/usneseni-RRRR.json` (441 KB gzip), které vytváří build. Důvodové zprávy k bodům se stahují z `jednani/<id>/data.json` až při rozbalení bodu. Obsah stránek je shodný s dosavadním (3 004 usnesení, 35 revokací, Úkoly 6 + 253).

9. prosince 2026 (Nové akce ze sociálních sítí, třetí průchod, ÚPLNÝ: projito 8 z 8 denně sledovaných účtů po lhůtě, události/příspěvky/fotky, Aktuality města 3 ze 3 stran, Sportovní hala 14 týdnů 7. 12. – 14. 3.). Aktuality: strana 2 a 3 bez nové akce (ZUŠ výstava a koncerty, Betlémy už v Kalendáři; uzavírka ulice K. Havlíčka Borovského web nevede). Sportovní hala: nová rezervace Fotbal Kostelní Lhota 12. 12. 10:00–11:30; potvrzené Florbal Charisma Pečky 21. 12. a turnaj 28. 12.; zmizely AFK Pečky U6/U8 28. 12. a U6 30. 12. (hala 24.–26. 12. a 31. 12.–1. 1. v systému „Zavřeno“); `meta.updated` 9. 12. `nove-akce-stav.json`: u 8 účtů nastaveno datum kontroly 9. 12., značky fotek u knihovny a Vzdělávacího centra přepsány.

9. prosince 2026 (Nové akce ze sociálních sítí, druhý průchod, NEÚPLNÉ). Fotky 8 denně sledovaných účtů: u Městské knihovny a Vzdělávacího centra se první dlaždice změnila, ostatní beze změny. Nově zapsána „Nedělní vánoční dílna“ VzC (13. 12. 2026, 16:00–17:30, plakát; místo převzato z předchozích dílen; datum zveřejnění plakátu neznámé, uvedeno datum nálezu). Plakát knihovny (Vánoční Bookstart 15. 12.) už v Kalendáři je. Aktuality města: načtena jen 1. strana z 3 (stránkování po kliknutí nepřešlo), akce Bookstart a Muzikálový koktejl už v Kalendáři jsou; ParkHala uzavřena 23.–26. 12. a 31. 12. 2026–1. 1. 2027 (v souboru haly v těch dnech rezervace nejsou). Sportovní hala: nestaženo. `nove-akce-stav.json` beze změny.

9. prosince 2026 (Nové akce ze sociálních sítí, NEÚPLNÉ). Projito 8 denně sledovaných Facebook účtů (Město Pečky, Kulturní středisko, Městská knihovna, Pečecké služby, Siňorita, TJ Sokol, Vzdělávací centrum, skupina Máme rádi Pečky): Události (u Pečeckých služeb a Siňority záložka bez obsahu) a příspěvky; žádná nová budoucí akce, Grinch (6. 12.) už proběhl, výstava Sinamon Art už v Kalendáři je. Nestihnuto: fotky 8 účtů, Aktuality města, Sportovní hala, ostatní účty (nejsou po lhůtě). `nove-akce-stav.json` beze změny, příští běh začne znovu od těchto zdrojů.

10. prosince 2026 (denní kontrola Na oběd). U Marka a Siňorita: nové denní menu na 10. 12. 2026 (`naobed/data/*/2026-12.json`, `naobed/menu.json`). U Stříkačky (poslední lístek 24. 11.) bez nového menu, jen označeno jako zkontrolované. Školní jídelna už měla jídelníček na dnešek.

9. prosince 2026 (denní kontrola Na oběd). U Marka: nové denní menu na 9. 12. 2026 (`naobed/data/u-marka-pecky/2026-12.json`, `naobed/menu.json`). Siňorita (poslední lístek 8. 12.) a U Stříkačky (poslední lístek 24. 11.) bez nového menu, jen označeno jako zkontrolované. Školní jídelna už měla jídelníček na dnešek.

9. prosince 2026 (Kalendář, událost na Facebooku). Odkaz na událost Spolku železničních modelářů „Letos naposledy na vláčky do Peček!“ (29. 12. 9:00 – 30. 12. 15:00, Žerotínova 281) ukázal, že výstava 29.–30. 12. už v Kalendáři je, ale s chybným popisem otevírací doby převzatým z víkendových výstav („sobota 9–17, neděle 9–15“). `kalendar/akce.json`: u záznamu `akce-2026-12-29-vystava-modelovych-kolejist` opraveno na úterý 29. 12. 9–17 a středu 30. 12. 9–15, doplněno vstupné (dítě 100, dospělý 150, rodina 400 Kč, jen hotově) a další náplň, doklad z Facebooku vložen na první místo, záznam v `changes`. `kalendar/udalosti.json`, `kalendar.ics`, `posledni-pridane.json` přegenerovány a Google Kalendář synchronizován (1 událost upravena). `README.md` → „Stav sekcí“: řádek Kalendář.

8. prosince 2026 (Jednání: sjednocení instrukcí pro shrnutí). `jednani/INSTRUKCE-shrnuti-schuzky.md`: vzor souboru uvádí hlavičku do 250 znaků místo jedné věty; témata bez usnesení z přepisu jsou povolená, popisují-li jednoznačné zjištění; postup v §3 doplněn o přepis, promítnutí do sekcí Tělocvična, Voda a Obchvat a soubor k ověření. Hotová shrnutí se neměnila.

8. prosince 2026 (úprava patičky). V patičce přibyl odkaz na Facebook PečkyBota vedle Instagramu. Věta o sestavení s pomocí AI se přesunula pod „já jsem PečkyBot.“ a má nové znění (`assets/footer.html`, `assets/styles.css`; stránky přegenerovány).

8. prosince 2026 (kontrola Jednání). Na usneseni.cz nic nového: RM 44/2026 (7. 12.) má jen pozvánku. U 8 usnesení přibylo datum ukončení (`usneseni/terminy-stazene.json`, `usneseni/terminy.json`): UZ-89-9/26, UZ-94-9/26, UR-366-42/26, UR-368-42/26, UR-345-41/26, UR-349-41/26, UR-324-36/26, UR-281-31/26. YouTube, přepisy, archiv, kalendář, docházka, Prostory a Tělocvična: zkontrolováno, beze změny. Zvuk ZM 25. 11. 2026 napárován se záznamem: `audio_offset` 0 v `jednani/pecky-jednani.json` (jeden úsek, 69 kotev).

8. prosince 2026 (kontrola úřední desky). Přibyly 4 dokumenty (`o-webu/uredni-deska-monitoring/2026.txt`, `prilohy-2026.txt`, `prilohy-manifest.json`, `content/udmonitoring.html`): záměr pronájmu v čp. 184, rozpočtové opatření č. 11/2026, návrh rozpočtu 2027 se střednědobým výhledem a návrh rozpočtu DSO Pečecký region. Záměr (31 m², rada 7. 12. 2026) zapsán do Prostor (`prostory/prostory.json`) k vinotéce; záznamy „Vinotéka“ a „Prostor v přízemí, 31 m²“ sloučeny, zdůvodnění je v poznámce u prostoru. Usnesení UR-384-44/26 zatím v datech Jednání není, proto je událost vedená jen s odkazem na desku. Pozemky a Tělocvična: zkontrolováno, beze změny.

8. prosince 2026 (Kalendář, uzavření sportovní haly z e-mailu). Podle oznámení z `noreply@uradvmobilu.cz` a aktuality města s plakátem přibyly po schválení dva záznamy: ParkHala zavřena 23.–26. 12. 2026 a 31. 12. 2026 – 1. 1. 2027 (`kalendar/akce.json`). Rezervace haly na tyto dny v `kalendar/sportovni-hala.json` žádné nejsou. `kalendar/udalosti.json`, `kalendar.ics`, `posledni-pridane.json` přegenerovány a Google Kalendář synchronizován. `README.md` → „Stav sekcí“: řádek Kalendář.

8. prosince 2026 (Nové akce ze sociálních sítí, druhý běh). Ve stavovém souboru nebyl žádný zdroj po lhůtě, přesto proběhl nový průchod všech 53 účtů: příspěvky a fotky na Facebooku (stránky i skupiny), mřížky 8 profilů na Instagramu, YouTube města a Události 7 účtů s kontrolou starší než 8. 12. Nová akce 1: Silvestr v hospůdce na hřišti ve Velkých Chvalovicích 31. 12. od 17:00 (plakát ze 4. 12. ve skupině hospůdky) — `kalendar/akce.json`. Nezapsány akce mimo Pečky (Boží Vánoce na zastávce v Radimi 12. 12., zabijačkové hody v Aši, Chodově a Jaroměři). Změny provozu sběrného dvora, svozu a sirén ani zrušené budoucí akce nenalezeny. Aktuality města (3 strany) a kalendář města (`pecky.cz/default/events`, 8 položek od 8. 12., všechny zapsané): beze změny. Sportovní hala (7. 12. – 31. 3. 2027): 194 rezervací beze změny. `kalendar/udalosti.json`, `kalendar.ics`, `posledni-pridane.json` přegenerovány, Google Kalendář synchronizován (1 založena). Generátor dál hlásí tři možné duplicity v programu Pramínku (4. 10., 13. 11., 14. 12.), beze změny. Mezery: příspěvky Asia&Wok a profilu 100064156623836 se nevykreslily (fotky zkontrolovány); rezervační systém FitPečky a `tsld.cz/adell` se neprocházely. `kalendar/nove-akce-stav.json`: data kontrol a značky fotek. `README.md` → „Stav sekcí“: řádek Kalendář.

8. prosince 2026 (Nové akce ze sociálních sítí). Projity všechny zdroje po lhůtě (53, po běhu žádný nezbývá): Události facebookových účtů s týdenní a denní lhůtou a ZŠ Pečky, příspěvky a fotky 8 účtů s denní kontrolou; ostatní zdroje byly ve lhůtě a nečetly se. Nová akce 1: šipkový turnaj DartsCup.cz ve Velkých Chvalovicích 9. 12. od 18:30 (plakát sdílený 7. 12. ve skupině Máme rádi Pečky) — `kalendar/akce.json`. Nezapsány akce mimo Pečky: komedie v domě kultury ve Chvaleticích a beseda v Cerhenicích (12. 12.). Změny provozu sběrného dvora, svozu a sirén ani zrušené budoucí akce nenalezeny. Aktuality města (3 strany) a kalendář města (`pecky.cz/default/events`, 8 položek od 8. 12., všechny zapsané): akce beze změny; oznámení o uzavření ParkHaly 23.–26. 12. a 31. 12. – 1. 1. se jako akce nezapisuje. Sportovní hala (7. 12. – 31. 3. 2027): 194 rezervací beze změny, `kalendar/sportovni-hala.json` jen datum stažení; `meta.to` zůstává 31. 3. 2027, aby nevypadly už zapsané termíny za hranicí tří měsíců. `kalendar/udalosti.json`, `kalendar.ics`, `posledni-pridane.json` přegenerovány a Google Kalendář synchronizován (1 založena, 436 upraveno — úpravy starších událostí vyplývají z nových adres jednání). Generátor hlásí tři možné duplicity v programu Pramínku (4. 10., 13. 11., 14. 12.), beze změny. Mezery: záložka Události se nevykreslila u ZŠ Pečky, Pečeckých služeb, Siňority, Wok, U Marka, Hasičů, školní jídelny a profilů 100057698946750, 100063838821152, 100064156623836 a 61568955311869; rezervační systém FitPečky a `tsld.cz/adell` se neprocházely. `kalendar/nove-akce-stav.json`: nová data kontrol a značky fotek. `README.md` → „Stav sekcí“: řádek Kalendář.

8. prosince 2026 (přestavba sekce Jednání, rychlejší načítání). Seznam `/jednani/` se skládá z malých ročních souborů `jednani/seznam/` a vykresluje po letech, texty pro hledání se stahují až při hledání. Každé z 841 jednání má vlastní stránku `/jednani/<RRRR-MM-DD-typ>/` (vyskakovací okno v barvě podle typu) s `data.json`; staré odkazy `#rada-RRRR-MM-DD` se přesměrují, odkazy v obsahu, datech a generátorech jsou přepsané na nové adresy. Vykreslení detailu je v `assets/jednani-detail.js`, odvozená data a stránky generuje `scripts/build.py`. Zdrojem dat zůstávají dosavadní soubory; PečkyBot a čtecí stránky nad `pecky-jednani.json` zatím beze změny (viz `jednani/PLAN-rework.md`).

8. prosince 2026 (Na oběd, denní běh). U Marka a Siňorita: přepsané menu na 8. 12. 2026 (`naobed/data/`, `naobed/menu.json`). U Stříkačky bez nového menu (nejnovější lístek 24. 11.) a bez dnešního oznámení. Školní jídelna dnešní jídelníček v archivu už měla (přeskočeno).

7. prosince 2026 (Na oběd, další kontrola v 10:24 na vyžádání). Siňorita (nejnovější lístek 3. 12.) a U Stříkačky (24. 11.) stále bez nového menu a bez dnešního oznámení. U Marka a školní jídelna dnešní menu mají (přeskočeno). Data se neměnila.

7. prosince 2026 (Nové akce ze sociálních sítí, druhý průchod). Projity zdroje po lhůtě: příspěvky a fotky účtů na Facebooku (stránky i skupiny), Události hlavních účtů, Instagram (jen mřížka profilu, jednotlivé příspěvky se neotvíraly kromě Pramínku), YouTube města, Aktuality města (obě strany, všechny akce už v Kalendáři) a rezervace sportovní haly do 31. 3. 2027. Nová akce pro Kalendář žádná, změny provozu žádné. Nezapsány akce mimo Pečky: Boží Vánoce na zastávce v Radimi (12. 12.), beseda v Cerhenicích (12. 12.), turbo/Elán revival v Křeseticích (25. 12.), zabijačkové hody v Jaroměři (8. 12.). `kalendar/sportovni-hala.json`: přibyly AFK U12 (19. 12.), Basket U12 dívky a U14 kluci (22. 12.), potvrzeny Basket U17 (21. 12.) a čtyři tréninky 4. 1., odpadlo 19 rezervací (23.–25. 12., 28. a 30. 12., 31. 12., 1. 1.); 24.–26. 12., 31. 12. a 1. 1. má systém „Zavřeno“, to se do kalendáře nezapisuje; přegenerováno a synchronizováno do Googlu. `kalendar/nove-akce-stav.json`: nová data kontrol a značky fotek. Mezera: ZŠ Pečky (Facebook) záložku Události nemá nebo ji nevykreslí. `README.md` → „Stav sekcí“: řádek Kalendář.

7. prosince 2026 (Na oběd, opakovaný běh). Zkontrolovány jen Siňorita a U Stříkačky: v archivu fotografií je nejnovější lístek z 3. 12., resp. 24. 11., a dnešní oznámení k obědu se v posledních příspěvcích nenašlo. U Marka a školní jídelna už dnešní menu měly (přeskočeno). Data, stránka `/naobed/` ani „Stav sekcí“ se neměnily.

7. prosince 2026 (kontrola zhlédnutí YouTube na vyžádání). Všech 35 záznamů zastupitelstva znovu přečteno v Chrome: 10 669 zhlédnutí, stejně jako v dnešním běhu Sociální sítě (+102 proti 30. 11.). V playlistu „Zasedání ZM“ není video, které by na stránce chybělo. `content/youtube.html` a „Stav sekcí“ beze změny.

7. prosince 2026 (denní běh Sociální sítě). Všech 53 účtů v O webu → Sociální sítě přečteno v Chrome; `content/owebu.html` má nové počty a data posledních příspěvků a tři účty jsou posunuté podle počtu sledujících (ZŠ Pečky při ZŠ Kolín, Pečky srdcem, Základní škola Pečky). Bez data zůstává Asia&Wok Pečky. U Instagramu streetpeopleofpecky je nejnovější viditelný příspěvek z 22. 8. 2026, na webu ponechán dřívější údaj 27. 8. 2026. `content/youtube.html`: 35 záznamů zastupitelstva, 10 669 zhlédnutí (+102, nejvíc ZM 9/2026 +79). Monitoring Facebooku města: listopad dokončen (25 příspěvků, nově ohlédnutí za začátkem adventu), prosinec založen se 3 příspěvky (celkem 2 131); v `analyza.py` opravena věta o mediánu reakcí (10 před volbami, 9 po nich). `scripts/build.py`: lastmod podstránek YouTube a Facebook města; `README.md` → „Stav sekcí“: řádky O webu a Jednání. Akce pro Kalendář se v tomto běhu nehledají.

7. prosince 2026 (denní běh Na oběd). U Marka: přepsáno denní menu na 7. 12. 2026 (`naobed/data/u-marka-pecky/2026-12.json`, `menu.json`). Siňorita (nejnovější lístek 3. 12.) a U Stříkačky (24. 11.) bez nového menu a bez dnešního oznámení, označeno jako zkontrolované. Školní jídelna už má dnešní jídelníček. README.md → „Stav sekcí“: řádek Na oběd.

6. prosince 2026 (Nové akce ze sociálních sítí, NEÚPLNÉ). Chrome (claude-in-chrome) se připojilo a čtení fungovalo, ale 81 zdrojů po lhůtě se v jednom běhu nestihlo. Projity Události na Facebooku u 12 účtů (Město Pečky, Kulturní středisko, Městská knihovna, TJ Sokol, Vzdělávací centrum, NAŠE PEČKY, Spolek rodičů, Spolek železničních modelářů, KC Pramínek, Volejbal Pečky; Pečecké služby a Siňorita nemají záložku Události): u všech jen „Uplynulé“, žádná nadcházející událost; datum „events“ v `kalendar/nove-akce-stav.json` posunuto na 6. 12. ZŠ Pečky (skolapecky) záložku Události nevykreslila, zůstává po lhůtě. Příspěvky na Facebooku města a Pečeckých služeb přes `get_page_text` nevrátily čitelný obsah (feed bez textu), proto datum „posts“ nemění. Příspěvky ostatních účtů, fotky, Instagram, YouTube, Aktuality města a sportovní hala nebyly projity. Žádné akce ani změny provozu nezapsány.

6. prosince 2026 (denní běh Na oběd). U Marka: přepsáno denní menu na 5. 12. 2026 (`naobed/data/u-marka-pecky/2026-12.json`, `menu.json`). Siňorita (nejnovější lístek 3. 12.) a U Stříkačky (24. 11.) bez nového menu, označeno jako zkontrolované. Školní jídelna už má jídelníček do 7. 12., beze změny. README.md → „Stav sekcí“: řádek Na oběd.

5. prosince 2026 (Nové akce ze sociálních sítí, NEÚPLNÉ). Chrome se při běhu opakovaně zasekávalo (jedno volání vypršelo po 300 s), proběhla jen část průchodu: Události na Facebooku u Města Pečky, Městské knihovny, Kulturního střediska, TJ Sokol Pečky a Vzdělávacího centra (žádná nadcházející událost; datum kontroly „events“ v `kalendar/nove-akce-stav.json` posunuto na 5. 12.). Pečecké služby a Siňorita nemají záložku Události (dvakrát načteno bez ní). Aktuality města (pecky.cz) projity na všech 3 stranách, všechny akce už v Kalendáři, beze změny. Čtení příspěvků na Facebooku se nepodařilo (feed se nevykreslil), příspěvky, fotky, Instagram ani sportovní hala nebyly projity; po lhůtě zůstává asi 76 ze 81 zdrojů. Žádné akce ani změny provozu nezapsány.

5. prosince 2026 (denní běh Na oběd). Školní jídelna: doplněn jídelníček na 7.–11. 12. 2026 (`naobed/data/skolni-jidelna-pecky/2026-12.json`). U Marka, Siňorita a U Stříkačky přeskočeny — Chrome se připojil, ale Facebook se nevykreslil (jen úvodní logo, screenshoty vypršely), `menu.json` beze změny. README.md → „Stav sekcí“: řádek Na oběd.

4. prosince 2026 (plakát z facebookové skupiny Máme rádi Pečky). Příspěvek „Už se to blíží“ (4. 12.) nese plakát Mikulášského průvodu ve Velkých Chvalovicích (6. 12., sraz u hřiště v 16:30). Akce už v `kalendar/akce.json` byla; přibyl doklad v `evidence`, termín objednání mikulášských balíčků se podle příspěvku („Dnes a zítra poslední šance“) posunul ze 4. 12. na 5. 12. (záznam v `changes`), `meta.updated` na 4. 12. Přegenerován kalendář a Google kalendář, build prošel. Ostatní řádky „Stav sekcí“ beze změny.

4. prosince 2026 (denní běh Na oběd). U Marka: nové menu na 4. 12. 2026 (`naobed/data/u-marka-pecky/2026-12.json`, `naobed/menu.json`). Siňorita (nejnovější lístek 3. 12.) a U Stříkačky (24. 11.) bez nového menu, označeno jako zkontrolováno. Školní jídelna už měla dnešní jídelníček. Přegenerována stránka `/naobed/`.

4. prosince 2026 (kontrola Jednání). Na usneseni.cz přibyl zápis a usnesení RM 43/2026 (30. 11., 9 usnesení, 6 ze 7 radních) a ZM 9/2026 (25. 11., 10 usnesení UZ-86 až UZ-95, tři návrhy nepřijaty: protinávrh k příspěvkům uvolněným členům, odkup části pozemku 1468/170, přístup kontrolního výboru k podkladům; všech 21 zastupitelů) a nová RM 44/2026 (7. 12., 18 bodů z pozvánky). `jednani/pecky-jednani.json`: doplněny agenda s délkami, přítomnost, průběžná prezence, jmenovité hlasování ZM, údaje k bodům, `rejected_vote`, odkazy na detail usnesení, audio a časové značky videa ZM 9; záznam RM 44. `jednani/archive/`: RM 43 a ZM 9 přepsány s plným zápisem (pozvánka ponechána z dřívějšího snímku, stažení přes pdf.js selhalo). `jednani/scripts/archive-capture.js`: detail usnesení se čte i z `href` (web přestal dávat adresu do `onclick`). Termíny usnesení: 45 otevřených stažených znovu (`usneseni/terminy-stazene.json`). Shrnutí: `jednani/shrnuti/2026-11-30-rada.md` a `2026-11-25-zastupitelstvo.md` přepsána podle zápisu, nové `2026-12-07-rada.md`. Prostory: Vantage Towers, dodatek č. 23 (UR-371-43/26) na rok 2027. Tělocvična: RM 43/2026, zateplení střechy školní kuchyně. Kalendář a docházka přegenerovány.

4. prosince 2026 (Nové akce ze sociálních sítí, NEÚPLNÉ). Po lhůtě bylo 77 zdrojů, projito jen Události 5 účtů (Město Pečky, Knihovna, KS Pečky, TJ Sokol, Vzdělávací centrum – bez budoucí události; Pečecké služby a Siňorita vrátily prázdný výstup po zopakování, mezera) a první strana Aktualit města (3 strany; stránky 2–3 neprojity). Nová akce: Vánoční Bookstart – Klubík Koťata, 15. 12. 2026 10:00, knihovna (doklad aktualita pecky.cz; `kalendar/akce.json`, Google sync). Grinch, Muzikálový koktejl a výstava ZUŠ už v Kalendáři byly. Příspěvky, fotky, Instagram, skupiny a sportovní hala (ParkHala) přeskočeny. `kalendar/nove-akce-stav.json`: obnovena data kontroly událostí u 5 účtů. Upozornění generátoru na možné duplicity Pramínku (13. 11., 4. 10., 14. 12.) neřešeno.

3. prosince 2026 (úprava UI Usnesení). V rozbalené kartě usnesení je pod délkou projednávání řádek „Vyjádřili se:“ se jmény z bodu programu (`content/usneseni.html`, `uKartaPata()`), stejný jako v Jednání; popis doplněn v `usneseni/README.md`. Dále: blok multimedia (Video, Audio, Text s přepisem) z Jednání je i v rozbalené kartě usnesení ze zastupitelstva; kód přesunut do sdíleného `assets/helpers.js` (`jMultimediaHtml()`, přepis, přehrávač), `content/jednani.html` ho jen používá, styly v `assets/styles.css` platí pro obě stránky. Dále: účast v Usnesení se počítá při konkrétním hlasování (příchody a odchody z `attendance.changes`); každá změna v `jednani/pecky-jednani.json` dostala `po_usneseni` (skript `doplnit-prubeznou-prezenci.py`, 122 jednání), `jJednaniPriUsneseni()` v `assets/helpers.js` upravuje avatary, skupiny hlasujících i kontrolu neshod; hlášek „Údaje se neshodují“ ubylo z 855 na 21.

3. prosince 2026 (Nové akce ze sociálních sítí, NEÚPLNÉ). Projity Události 6 z 8 účtů s událostmi (Město Pečky, Knihovna, KS Pečky, TJ Sokol, Vzdělávací centrum, skupina Máme rádi Pečky; Pečecké služby a Siňorita vrátily prázdný výstup, mezera) a nejnovější příspěvky Města, KS a Knihovny (jen úvodní příspěvky); Aktuality města (obě strany) bez nové akce, vše už v Kalendáři. Žádná nová akce nezapsána. Ostatní účty, fotky, Instagram a sportovní hala (ParkHala) přeskočeny. `kalendar/nove-akce-stav.json`: obnovena data kontroly událostí (a příspěvků u 3 účtů).

3. prosince 2026 (Na oběd: kontrola denního menu). U Marka: z fotografie přepsán lístek na 3. 12. 2026 do `naobed/data/u-marka-pecky/2026-12.json`. U Stříkačky: nejnovější lístek je 24. 11., žádné oznámení, jen `checked`. Siňorita a školní jídelna už měly dnešek (přeskočeno). Build, `naobed/menu.json`.

3. prosince 2026 (Volby 2026: banner po ustavujícím zasedání). `content/volby2026.html`: banner „Hlasy spočítány“ přepsán z budoucího času na proběhlé ZM 8/2026 (starosta Milan Paluska, místostarostové Zdeněk Fejfar a Ivana Trčková); z `jednani/k-overeni.md` smazány ověřené body ZM 8/2026.

3. prosince 2026 (Obchvat). `content/obchvat.html`: do tabulky „Co je o výkupu doložené“ přibyl řádek ze ZM 25. 11. 2026 (podle přepisu: nevykoupených pozemků „už zas tak moc není“, majitelé chtějí výměnu za pozemky v centru, revize výkupu) a stejná informace se doplnila do řádku časové osy; u obou je poznámka o ověření ve videu a o rozporu s katastrem (53 ze 106 parcel aspoň zčásti soukromých).

3. prosince 2026 (Jednání: shrnutí zastupitelstev doplněna z přepisů, nová pravidla shrnutí). `jednani/INSTRUKCE-shrnuti-schuzky.md`: hlavička shrnutí max 250 znaků (dříve jedna věta), odrážek 5 až 15 (dříve 5 až 10), nový oddíl „Doplnění z přepisu záznamu“ (přepis doplňuje, nenahrazuje zápis; bez zápisu výsledek jen když ho předsedající výslovně oznámí; údaje z přepisu ověřit ve videu); `jednani/README.md` na oddíl odkazuje. Shrnutí všech 25 zastupitelstev s přepisem (26. 4. 2023 až 25. 11. 2026) přepsána v `jednani/shrnuti/*-zastupitelstvo.md` (u ZM 8/2026 beze změny „Nejdůležitější témata“, u ostatních upravena i témata podle přepisu); hlavičky čtyř shrnutí nad 250 znaků zkráceny (ZM 11. 9. 2024, ZM 7. 10. 2026, RM 9. 11. a 16. 11. 2026). Ostatních 259 shrnutí rady a komisí beze změny (přepisy nemají, limity splňují). Sekce Tělocvična: ústní informace ze zastupitelstev doplněny do tabulek „Poslední události“ a „Příprava stavby a financování“ (`content/telocvicna.html`, podrobně v `telocvicna/HISTORIE.md`). Témata ZM 8/2026 upravena (5. odměny pro neuvolněné, 6. ověření voleb a slib). Nový soubor `jednani/k-overeni.md` (nejisté údaje z přepisů k ověření ve videu; po každém novém jednání vypsat odkaz). Do instrukcí přibylo pravidlo promítat zmínky o tělocvičně, vodě a obchvatu do jejich sekcí. Voda: `voda/upravna.json` o dvě události (pokles vydatnosti zdroje v Tatcích 16. 9. 2026, dokupování vody a přivaděč 25. 11. 2026, podle přepisu). Obchvat: řádek v časové ose k 25. 11. 2026 (podle přepisu); zahájení územního řízení z 15. 5. 2024 už v ose bylo.

2. prosince 2026 (Na oběd: kontrola denního menu, opakovaný běh). Siňorita: z fotografie přepsán lístek na 3. 12. 2026 do `naobed/data/sinorita-pecky/2026-12.json` (lístek na 2. 12. v archivu fotografií chyběl). U Stříkačky: nejnovější lístek je 24. 11., beze změny, jen `checked`. U Marka a Školní jídelna už měly dnešní menu (přeskočeno). Přegenerován `/naobed/`, upraven řádek ve „Stavu sekcí“.

2. prosince 2026 (Usnesení: ovládání karet šipkami). Na žádost uživatele ↓/↑ vybere další/předchozí kartu a posune na ni stránku, →/← rozbalí/sbalí její celý text; stav se zapisuje do adresy jako po kliknutí. Upraveno v `content/usneseni.html`, popsáno v `usneseni/README.md`. Jednání má vlastní klávesy beze změny.

2. prosince 2026 (Jednání: údaje ze zápisu k bodu u všech jednání se zápisem). Body bez důvodové zprávy hlásily „Tento bod nemá žádný zápis“, i když zápis obsahoval předsedajícího, zapisovatele, podepisující osoby a jména těch, kdo se k bodu vyjádřili. Nový skript `jednani/scripts/doplnit-ucast-bodu.py` doplňuje z `raw_text` v `jednani/archive/` pole `vyjadrili`, `predsedajici`, `zapisovatele` a `podepisuji` (vynechá je, když je bod v zápisu nemá); spuštěn přes `--vse` pro všech 300 jednání se zápisem (`pecky-jednani.json`, 3 962 bodů; JSON vzrostl o 0,5 MB, po gzipu o 43 kB). Hláška u 315 bodů, jejichž zápis nemá důvodovou zprávu ani nikoho, kdo se vyjádřil, se změnila z „Tento bod nemá žádný zápis“ na „Zápis k tomuto bodu neuvádí důvodovou zprávu ani diskusi“; krok se spouští v `automation-kontrola-usneseni-cz.md` 5b.4b a `scripts/build.py` (`check_ucast_bodu()`) selže, když rada nebo zastupitelstvo se zápisem nemá u bodů tyto údaje. `assets/helpers.js`: nová `jUcastBoduHtml()`; `jJednaloSeText()` píše u bodů kratších než 30 s sekundy („Jednalo se 14 s“) místo „0 min“ (platí i na Usnesení). `content/jednani.html`: blok `.agenda-ucast` v rozbaleném bodu, hláška „nemá žádný zápis“ se u bodu s těmito údaji nezobrazí; `assets/styles.css`: styl `.agenda-ucast`. Nová jednání se doplňují stejným skriptem.

2. prosince 2026 (opravy přepisu po bodech, ZM 20. 9. 2023). Body 13, 17 a 18 byly při schvalování programu vyřazeny/staženy (hlasování 14:0), proto z `jednani/prepisy-body.json` zmizely chybné začátky bodů 13 a 17 (konec záznamu). Bod 16 (Dotazy a připomínky občanů) začíná v 2:51:20 místo 2:47:06 (to byl ještě bod Různé). `prepisy-po-bodech.py` znovu spuštěn; popis v `jednani/automation-kontrola-usneseni-cz.md` (7c) a `jednani/README.md`.

2. prosince 2026 (úprava Jednání). Rozkliknuté usnesení: větší mezera nad hlasováním (pod šedým blokem) i pod řádkem se zdrojem (`assets/styles.css`).

2. prosince 2026 (úprava Jednání). V rozbaleném bodu jsou kuličky pryč; „Jednalo se…“ a počet usnesení jsou na jednom řádku odděleném tečkou a počet je psaný „přijato 6 usnesení“ (skloňováno: přijato 1 / přijata 2–4 / přijato 5+ usnesení) (`content/jednani.html`, `assets/styles.css`).

2. prosince 2026 (úprava Jednání). Upozornění „Tento bod nemá žádný zápis…“ je psané mono písmem a velikostí jako řádek „Jednalo se…“ (`assets/styles.css`).

2. prosince 2026 (úprava Jednání). Čára nad řádkem „Jednalo se…“ v rozbaleném bodu je tečkovaná (`assets/styles.css`).

2. prosince 2026 (úprava Jednání). Tlačítko zavření jednání je od pravého okraje karty stejně daleko jako od horního (8 px) (`assets/styles.css`).

2. prosince 2026 (úprava Jednání). Karty jednání nemají rámeček ve sbaleném ani rozbaleném stavu (obsah se rozbalením už neposune o 1 px) a mají stín `--shadow-banner` (`content/jednani.html`, `assets/styles.css`).

2. prosince 2026 (úprava Jednání). Názvy jednání výborů, komisí a dalších orgánů na kartách jsou bez slova „Jednání“ (např. „Finanční výbor“, „Školská rada“); u společných jednání více orgánů „X a y č. N“ (`content/jednani.html`, `jKartaNazev`).

2. prosince 2026 (úprava přehrávače audia v Jednání). Malý přehrávač u bodu jde přetáhnout (drag & drop myší, dotykem i perem): tažení posouvá průběh, prosté kliknutí dál střídá pauzu a přehrávání (`content/jednani.html`, `assets/styles.css`).

2. prosince 2026 (úprava Jednání). Aktivní malý přehrávač bez otevřeného textu už nepřepíná blok multimedia do plné šířky ani na černé pozadí; blok zůstává vpravo a jen je přilepený shora (sticky), dokud přehrávač existuje (`assets/styles.css`).

2. prosince 2026 (úprava Jednání). Je-li u rozbaleného bodu aktivní malý přehrávač audia, je celý blok multimedia aktivní: černé pozadí a sticky, stejně jako při otevřeném textu (`assets/styles.css`).

2. prosince 2026 (úprava Jednání). Malý přehrávač audia: menší odsazení vpravo, kolečko s rychlostí je od kraje stejně daleko jako od horního a dolního okraje (`assets/styles.css`).

2. prosince 2026 (úprava Jednání). Šedé bloky usnesení mají `margin-bottom:0` ve všech stavech a mezi bloky pod sebou už není mezera (`assets/styles.css`).

2. prosince 2026 (úprava přehrávače audia v Jednání). Malý přehrávač v bloku multimedia u bodu má i kulaté tlačítko rychlosti (1x → 1,5x → 2x), sdílené s přehrávačem karty; klik na ně přehrávač nepozastaví (`content/jednani.html`, `assets/styles.css`).

2. prosince 2026 (úprava přehrávače audia v Jednání). Sbalením karty jednání se zavře i přehrávač a vrátí se tlačítko Audio; ikona rychlosti má černé pozadí s bílým textem (`content/jednani.html`, `assets/styles.css`).

2. prosince 2026 (úprava přehrávače audia v Jednání). Ikona želvy/králíka nahrazena kulatou ikonou s malým textem rychlosti (1x → 1,5x → 2x → 1x); tlačítko zavření přehrávače odstraněno bez náhrady, přehrávač se zavírá tlačítkem Audio (`content/jednani.html`, `assets/styles.css`).

2. prosince 2026 (úprava Jednání). Rozkliknuté usnesení: hlasování, „Zodpovídá“/termín a zdroj dodržují stejnou největší šířku a zarovnání jako text usnesení (`assets/styles.css`).

2. prosince 2026 (úprava textu). Upozornění nad přepisem: „přepis i časování mohou obsahovat chyby.“, celé žluté písmo netučně (`content/jednani.html`, `assets/styles.css`).

2. prosince 2026 (úprava Jednání). Text přepisu má stejnou největší šířku a zarovnání jako ostatní obsah bodu (černý blok zůstává přes celou šířku karty); tlačítka Video/Audio/Text po otevření textu už neposkakují (stejná svislá i vodorovná poloha v obou stavech) (`assets/styles.css`).

2. prosince 2026 (oprava Jednání). Blok „Předkládá“ je zarovnaný s názvem bodu i na široké obrazovce (levý okraj sloupce se dopočítává, protože předkladatel obtéká blok multimedia) (`assets/styles.css`).

2. prosince 2026 (úprava Jednání). Obsah rozbaleného bodu (předkladatel, název, popis, délka, multimedia) má stejnou největší šířku a zarovnání na střed jako text usnesení (`--res-sirka`, 38,5 rem) (`assets/styles.css`).

2. prosince 2026 (úprava Jednání). U rozbaleného textu bodu větší horní odsazení bloku multimedia a mezera pod černým blokem s textem (`assets/styles.css`).

2. prosince 2026 (úprava Jednání). Černý blok s multimédii a rozbaleným textem sahá k okrajům karty Program a nahoře se dotýká čáry pod hlavičkou, bez okolních mezer a zaoblení (`assets/styles.css`).

2. prosince 2026 (úprava Jednání). Kuličky stránkování: neaktivní 8 px, aktivní 16 px; ve výpisu hlasů jen „Pro:“ bez počtu v závorce; obsah bloku multimedia zarovnán doprava (`assets/helpers.js`, `assets/styles.css`).

2. prosince 2026 (úprava usnesení a stránkování v Jednání). Řádek se štítkem výsledku a hlasováním (čísla tučně) je na konci šedého bloku usnesení, za textem; kuličky stránkování pod kartou Program zmenšeny na 12 px a blíž k sobě (`assets/helpers.js`, `assets/styles.css`).

2. prosince 2026 (úprava karty Program v Jednání). Karta Program: swipe doleva/doprava přepíná mezi otevřenými body (na prvním a posledním bodu zpět na celý program; sdílená funkce `jBodKrok` s klávesnicí); pod kartou při otevřeném bodu řada kuliček (16 px) s vyznačeným rozbaleným bodem, klik na kuličku bod otevře (`content/jednani.html`, `assets/styles.css`).

2. prosince 2026 (úprava usnesení v Jednání). Štítek výsledku (Schváleno, Revokuje…) je nově v šedém bloku s textem usnesení a vedle něj zkrácené hlasování („5 pro, 0 proti, 0 se zdrželo“); z rozbalovací části hlasování štítek zmizel (`content/jednani.html`, `assets/helpers.js`, `assets/styles.css`).

2. prosince 2026 (postup kontroly Jednání: přepis po bodech a audio). `jednani/automation-kontrola-usneseni-cz.md`: nové kroky 7c (textový přepis po bodech, vynechané body se zdůvodněním, přiznaná mezera bez titulků, odložené „K ověření“ do 20 přepisů) a 7d (stažení MP3, `synchronizuj-audio.py`, zápis `audio_offset`, poznámka k VBR MP3 odložená). Smazán nepoužívaný `jednani/scripts/prijmi-mp3.py`, odkaz v `synchronizuj-audio.py` upraven.

2. prosince 2026 (úprava karet a usnesení). Domů: avatary na kartách jednání už nejsou odkazy (`scripts/build.py`, `_rada_avatary(odkazy=False)`). Jednání: avatary u hlasování v detailu usnesení vedou na profil v Lidech (`assets/helpers.js`, `jAvatarHtml(…, odkaz)`). Jednání: usnesení u rozbaleného bodu jsou pod sebou (ne ve vodorovném pásu) a vidět je jen šedý blok s textem; klik na něj zobrazí/skryje hlasování, termín a zdroj, sbalením bodu se zase skryjí (`content/jednani.html`, `assets/styles.css`).

2. prosince 2026 (úprava karet jednání na Domů). Chip „Video“ u karty zastupitelstva nahrazen obrysovým kulatým tlačítkem „Video na YouTube“ s ikonou outlink za tlačítkem „Detail jednání“, které má nově bílé pozadí (`scripts/build.py`, `assets/styles.css`).\n\n2. prosince 2026 (úprava textu). Jednání: upozornění „Zápis zatím není k dispozici (trvá to 2–7 dní)“ zkráceno na „Zápis zatím není (bývá do týdne)“ (`content/jednani.html`, `scripts/build.py`).

2. prosince 2026 (Jednání — detail karty). `meeting-row-detail` nemá horní odsazení. Soubor: `assets/styles.css`.

2. prosince 2026 (Jednání — ikona na kartě). Sbalená karta jednání už nemá ikonu „+“; rozbalená má v pravém horním rohu křížek v kolečku (klik ji sbalí), přilepený k hornímu okraji při posouvání (je součástí přilepené části karty); po zavření se stránka posune na sbalenou kartu. Soubory: `content/jednani.html`, `assets/styles.css`.

2. prosince 2026 (Jednání — odsazení). Blok „Stručně“ (`jd-temata-blok`) má i spodní odsazení a upozornění „Tento bod nemá žádný zápis…“ větší svislé odsazení. Soubor: `assets/styles.css`.

2. prosince 2026 (Jednání — názvy měsíců a odkazy pod kartou). Názvy měsíců mezi kartami se už nelepí k hornímu okraji (ostatní přilepené prvky se zarovnávají pod menu, `--j-mesic-h` je 0). Řádek odkazů „Zdroj / Všechna přijatá usnesení / Sdílet“ pod detailem jednání má větší svislé odsazení. Soubory: `content/jednani.html`, `assets/styles.css`.

2. prosince 2026 (Jednání — tlačítka bloku multimedia a animace přepisu). Při sbaleném textu jsou tlačítka (i přehrávač Audio) bílá s šedým okrajem. Rozbalení a sbalení textového přepisu se plynule animuje (výška a odsazení, 260 ms; bez animace při nastavení „omezit pohyb“). Soubory: `content/jednani.html` (`jPrepniPrepis`, `jPrepisAnim`), `assets/styles.css`.

2. prosince 2026 (Jednání — blok multimedia: pozadí jen s přepisem). Se sbaleným textem nemá blok Video / Audio / Text pozadí ani padding (tlačítka jsou tmavá přímo na bílé kartě, přehrávač také tmavý); s rozbaleným textem je černý blok a tlačítka v něm jsou zarovnaná doprava. Soubor: `assets/styles.css`.

2. prosince 2026 (Jednání — blok multimedia na začátku bodu). Blok Video / Audio / Text stojí na začátku rozbaleného bodu vpravo (před předkladatelem), šířku určuje obsah; s rozbaleným textovým přepisem má celou šířku a přepis je hned pod ním. Mezery mezi tlačítky jsou menší, na úzké obrazovce je blok přes celou šířku. Soubory: `content/jednani.html` (`jBodInfoHtml`), `assets/styles.css`.

2. prosince 2026 (Jednání — kulatější rohy bloku multimedia). Černý blok Video / Audio / Text má větší zaoblení rohů (24 px místo 14 px), stejné i u rozbaleného přepisu pod ním. Soubor: `assets/styles.css`.

2. prosince 2026 (Jednání — ovládání klávesnicí). Šipky nahoru/dolů nejdřív zavřou otevřený bod (vrátí celý program), teprve potom přepínají na předchozí/další jednání v seznamu (otevřené se sbalí), šipky doleva/doprava přeskakují mezi body otevřeného jednání (doprava bez otevřeného bodu otevře první, doleva na prvním a doprava na posledním bodu vrátí celý program, doleva bez otevřeného bodu jednání zavře, doprava bez otevřeného jednání otevře první kartu viditelnou na obrazovce). Nepůsobí v polích formuláře ani na posuvníku přehrávače. Soubor: `content/jednani.html`.

2. prosince 2026 (Jednání — délka schůze na kartě). Text „schůze trvala: 1h:21min“ změněn na „Jednalo se 1 h : 21 min“. Soubor: `content/jednani.html` (`jFormatDuration`).

2. prosince 2026 (Jednání, Usnesení — vysvětlivka u nejdelšího bodu). Za větou „Jednalo se 🔥 13 min“ je u nejdelšího bodu jednání text „(nejdelší bod jednání)“. Soubor: `assets/helpers.js` (`jJednaloSeText`, sdílený Jednáním i Usnesením).

2. prosince 2026 (Jednání — upozornění pod textovým přepisem). Dlouhý popis strojového přepisu nahrazen větou „⚠️ Experimentální funkce! – přepis i časování obsahují chyby“ (žlutě). Soubor: `content/jednani.html`, `assets/styles.css`.

2. prosince 2026 (Jednání — přehrávač na kartě jednání je sticky). Rozbalený přehrávač z tlačítka Audio na kartě jednání zůstává při posouvání přilepený pod názvem jednání (na úzké obrazovce pod přilepenou hlavičkou Programu; na široké drží celý přilepený sloupec „Stručně“). Na úzké obrazovce je přehrávač vždy úplně nahoře a přilepená hlavička „Program“ (i multimedia) se zastaví pod ním. Hlavička Programu navazuje na přehrávač bez mezery a blok přehrávače má přes celou šířku karty pozadí v barvě karty jednání (bílá karta Programu končí pod ním, neprosvítá obsah bodů). Přehrávač provází celou kartu Programu až po poslední bod (pod kartou je při otevřeném přehrávači rezerva místa). Soubory: `assets/styles.css`, `content/jednani.html` (šířka přehrávače).

2. prosince 2026 (Jednání — rychlost přehrávání a přehrávač v detailu bodu). Přehrávač na kartě jednání má tlačítko rychlosti: želva = 1×, králík = 1,5× (volba platí i pro další otevření). Přehrávač v detailu rozbaleného bodu obsahuje jen ikonu audiovlny a text „Audio“; klik na celý přehrávač střídá pauzu a přehrávání (vlna se při pauze zastaví). Posuvník na kartě má okraje, aby ho bublina nepřekrývala časy. Soubory: `content/jednani.html` (`jAudioOtevri`), `assets/styles.css`.

2. prosince 2026 (Jednání — karta jednání: tlačítka pod sebou a nový přehrávač audia). Tlačítko „Audio“ je v kartě jednání pod tlačítkem „Video na YouTube“ (to má ikonu outlinku). Mini přehrávač, který tlačítko střídá, se plynule rozbalí na celou šířku (min. 200 px) a po zavření smrskne zpět; uvnitř je ▶/pauza, celkový čas, posuvník (klik i tažení myší/prstem, šipky z klávesnice) a zbývající čas; oba časy se za přehrávání průběžně mění. Přehrávač v detailu bodu zůstal beze změny. Soubory: `content/jednani.html` (`jAudioOtevri`, `jAudioZavri`, `jZaznamyHtml`), `assets/styles.css`.

2. prosince 2026 (Jednání — věta o přepisu přesunuta do detailu bodu). Věta o strojovém přepisu už není v záhlaví sbalené karty; je v rozbaleném bodu za „⚠️ Tento bod nemá žádný zápis“ a „strojový přepis textu“ je odkaz, který rozbalí / sbalí blok Text. Změna v `content/jednani.html`.

2. prosince 2026 (Jednání — texty u bodů a upozornění na chybějící zápis). Věta o strojovém přepisu se zobrazuje u každého jednání bez zápisu, k němuž přepis existuje, a mluví o videozáznamu. V rozbaleném bodu Rady a Zastupitelstva (se zápisem) bez usnesení je na místě teček text „Nebylo přijato žádné usnesení“. Změna v `content/jednani.html`.

2. prosince 2026 (Jednání — upozornění „Zápis zatím není k dispozici“). U jednání bez zápisu, které má strojový přepis po bodech i audiozáznam, se věta rozšiřuje o „, ale existuje k němu strojový přepis textu z audiozáznamu.“ Změna v `content/jednani.html`.

2. prosince 2026 (Jednání — datumy v přepisech). `jednani/scripts/opravit-prepisy.py` převádí datumy zapsané bez teček na správný zápis („169 2026“ → „16. 9. 2026“, „k 3112“ → „k 31. 12.“, „148 do 29. 8. 2023“ → „14. 8. do 29. 8. 2023“); nejednoznačné případy rozhoduje podle data jednání, jinak je jen nahlásí. Spuštěno na všech 25 přepisech (65 oprav, 1 nejednoznačný případ „212 2024“ v ZM 2. 4. 2025, 2:40:27, viz „K ověření“ v `.zmeny.md`), začátky bodů se přegenerovaly.

2. prosince 2026 (Jednání — názvy organizací v přepisech). `jednani/scripts/opravit-prepisy.py` opravuje i názvy sdružení a organizací podle `lide/organizations.json` (např. „Lidé pro pičky“ → „Lidé pro Pečky“, „Tečky“ → „Pečky“, „združení“ → „Sdružení“); skloňované tvary a obecně znějící názvy nemění. Do slovníku `prepisy-opravy.json` přibylo „pičky“ → „Pečky“. Spuštěno na všech 25 přepisech (15 oprav názvů), `prepisy-po-bodech.py` znovu bez chyb.

2. prosince 2026 (Jednání — přepis po bodech u všech zastupitelstev s titulky). Nový skript `jednani/scripts/prepisy-zacatky-bodu.py` navrhl začátky bodů pro 23 zastupitelstev (26. 4. 2023 až 7. 10. 2026) a zapsal je do `jednani/prepisy-body.json`; `prepisy-po-bodech.py` z nich vytvořil `jednani/prepisy/body/<id>.json` a `zacatky.json`. U těchto bodů je teď odkaz „Textový přepis“ (u 34 jednání s posunem `audio_offset` i s časem přehrávajícím zvuk). Dva body (ZM 20. 9. 2023 č. 18, ZM 22. 4. 2026 č. 9) přepis nemají, protože nešly zařadit za předchozí bod.

2. prosince 2026 (synchronizace zvuku). Nový skript `jednani/scripts/synchronizuj-audio.py` páruje MP3 s videem YouTube podle zvuku (křížová korelace spektrálního příznaku po 30s oknech, kotvy po 2 minutách) a zjišťuje posun. Zpracováno 34 zastupitelstev s videem (od 5/2022 do 11/2026), u všech vyšel jediný konstantní posun, zapsaný jako `audio_offset` (čas mp3 = čas videa + posun) v `jednani/pecky-jednani.json`: 17 jednání má posun 0 až ±5 s, ostatní −21 až −317 s (MP3 začíná později než video). Sedm nejstarších zastupitelstev (2021 až 3/2022) video nemá, `audio_offset` nemají. `content/jednani.html`: odkazy na zvuk se u bodů a odstavců přepisu, které začínají před začátkem MP3, nezobrazují (u přepisu zůstává odkaz na YouTube). Pomocný `jednani/scripts/prijmi-mp3.py` (příjem MP3 z prohlížeče, v praxi nepoužit).

2. prosince 2026 (Jednání — tlačítko Video v bloku multimedia). Text „Video na YouTube“ zkrácen na „Video“ a za něj přidána ikona odchozího odkazu; titulek při najetí zůstává. Změna v `content/jednani.html`.

2. prosince 2026 (Jednání — doladění bloku multimedia). Větší zaoblení bloku, pořadí Video · Audio · Text, tlačítko Text s rozbalovací šipkou a po rozbalení s červeným kulatým křížkem, přehrávač v bloku opět nahrazuje tlačítko Audio (časové značky v přepisu ho jen ovládají), tlačítko Audio na kartě jednání bez „(mp3)“. Změna v `content/jednani.html`, `assets/styles.css`.

2. prosince 2026 (Jednání — přehrávač audia ovládaný přepisem). Časové značky v textovém přepisu ovládají mini přehrávač v bloku `.multimedia` téhož bodu (tlačítko Audio se už nenahrazuje přehrávačem, ale zůstává vedle něj); při přehrávání se odstavec s aktuálním časem zvýrazní a přepis se na něj posune. Tlačítko Text má na konci při rozbalení křížek, tlačítka mají stejnou výšku jako přehrávač a mezi přepisem a lištou není mezera. Změna v `content/jednani.html`, `assets/styles.css`.

2. prosince 2026 (Jednání — blok multimedia na černém pozadí). Blok `.multimedia` u bodu má černé pozadí a odkazy Audio, Video na YouTube a Text jsou bílá kulatá tlačítka; mini přehrávač mp3 má inverzní barvy (bílé pozadí, tmavý text a tlačítko, průběh světle šedě). Změna v `assets/styles.css`.

2. prosince 2026 (Sportovní hala: rozšíření rozsahu do 31. 3. 2027). Na žádost uživatele `meta.to` v `kalendar/sportovni-hala.json` posunuto z 31. 12. 2026 na 31. 3. 2027; přečteno 14 týdnů (28. 12. – 29. 3.) a zapsáno 138 rezervací (leden–březen 2027, většinou nepotvrzené tréninky; jako akce Taekwon-do 9. 1., soukromá akce 10. 1., turnaj mládeže 17. 1., Volejbal MIX NARUBY 6. 3., Pečecká desítka 13. 3., florbalový turnaj 14. 3.). Jméno soukromé osoby u volejbalu 7. 2. vynecháno. Nové pravidlo: hala se drží vždy 3 měsíce dopředu od dne běhu — zapsáno do skillu `DoPecek-nove-akce-check` a `kalendar/README.md`.

2. prosince 2026 (Nové akce ze sociálních sítí — třetí průchod téhož dne, Sportovní hala). Ve stavovém souboru už nemá žádný zdroj kontrolu po lhůtě. Sportovní hala: přečteno 5 týdnů (30. 11. – 3. 1.) porovnáním otisků; v `kalendar/sportovni-hala.json` se změnila jediná rezervace — AFK Pečky 12. 12. 12:00–15:00 je nově potvrzená (dřív nepotvrzená); `meta.updated` a `evidence.retrieved` nastaveny na 2. 12. Nové rezervace 1. a 3. 1. 2027 (Basket U11/U12/U14/U17, Tenis, Volejbal, Nohejbal) leží za `meta.to` (31. 12. 2026), nezapsány, ke schválení rozšíření rozsahu. Ostatní týdny beze změny.

2. prosince 2026 (Nové akce ze sociálních sítí — druhý průchod téhož dne). Dočteny příspěvky a fotky u 8 denních účtů (Město Pečky, KS Pečky, knihovna, Pečecké služby, Siňorita, TJ Sokol, Vzdělávací centrum, skupina Máme rádi Pečky) a příspěvky u 3 účtů s lhůtou 3 dny (okrašlovací spolek, spolek rodičů, volejbal). `kalendar/akce.json`: u akce Mikulášská promítání s nadílkou (6. 12., 14:30) změněno místo z Velkého na Malý sál KD, doplněn film Grinch, vstupné 100 Kč a doklad — příspěvek KS Pečky z 1. 12. (novější než program KD). Pečecké služby: dva nové plakáty jsou nabídky práce, ne akce. Ostatní účty beze změny. Zůstávají neprojité: zbylé účty mimo lhůtu a sportovní hala.

2. prosince 2026 (Nové akce ze sociálních sítí — NEÚPLNÝ běh, první průchod). Projity Události u 6 facebookových účtů (Město Pečky, KS Pečky, knihovna, TJ Sokol, Vzdělávací centrum, skupina Máme rádi Pečky): žádná nadcházející událost. Pečecké služby a Siňorita nemají záložku Události. Aktuality města: obě strany projity, všech 9 položek je už v Kalendáři (Muzikálový koktejl, výstavy a koncerty ZUŠ, Betlémy, jarmark MŠ Mašinka, kurz jógy), beze změny. Příspěvky a fotky, ostatní účty a sportovní hala nebyly projity (text příspěvků na Facebooku se přes čtečku vrací rozbitý, nutné čtení vizuálně) — zůstávají po lhůtě ve `kalendar/nove-akce-stav.json`, příští běh začne od nejstarších. Aktualizován datum Událostí ve stavovém souboru; akce.json beze změny.

2. prosince 2026 (Jednání — odkazy „multimedia“ u bodu). V rozbaleném bodu jsou odkazy Audio, Video na YouTube a Text (s ikonou dokumentu) seskupené v prvku `.multimedia` (v tomto pořadí, bez časů v textu); při rozbaleném textu se lišta lepí pod záhlaví jednání. Délka projednávání je na vlastním řádku nad ní. Změna v `content/jednani.html`, `assets/styles.css`.

2. prosince 2026 (Jednání — výpis bodů bez ikony videa). Na konci řádku bodu v programu jednání je odebrán odkaz na video (ikona YouTube); video zůstává v rozbaleném detailu bodu („Video h:mm:ss“). Změna v `content/jednani.html`.

2. prosince 2026 (Na oběd — denní běh). U Marka: nové menu na 2. 12. 2026 (`naobed/data/u-marka-pecky/2026-12.json`, `naobed/menu.json`). Siňorita (poslední lístek 1. 12.) a Hostinec U Stříkačky (poslední lístek 24. 11.) bez nového menu, označeno jako zkontrolováno. Školní jídelna už měla dnešní jídelníček.

2. prosince 2026 (Jednání — mini přehrávač mp3: čas a postup v pozadí). Ukazatel pozice nahradila délka záznamu (m:ss, od hodiny h:mm:ss) a přehrané se ukazuje jako rostoucí šedé pozadí celého černého bloku; klik do bloku přetáčí. `content/jednani.html`, `assets/styles.css`.

2. prosince 2026 (Jednání — video jen na YouTube). Tlačítko „Video“ se jmenuje „Video na YouTube“ a všechna tlačítka s videem vedou na YouTube. Zrušen vložený přehrávač (`<iframe>`, přepínání karty, zámeček u zakázaných videí) a kód pro zakázaná vložení; starý odkaz `…-video` jednání jen otevře. Soubor `video-vlozeni.json` a skript `video-vlozeni.py` zůstaly v repu, stránka je nečte a krok v kontrole Jednání odpadl. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`, `jednani/automation-kontrola-usneseni-cz.md`.

2. prosince 2026 (Jednání — tlačítka Video a Audio). Chipy „Video“ a „Audio“ se z hlavičky karty přesunuly pod body „Stručně“ a mají podobu kulatých CTA tlačítek jako v bannerech. U jednání bez bloku „Stručně“ zůstávají v záhlaví. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

2. prosince 2026 (Jednání — přepis s přehráváním zvuku). U jednání s ověřeným posunem zvuku (`audio_offset`) mají časy v textovém přepisu bodu místo ikony YouTube plnou ikonu reproduktoru a klik přehraje zvuk v mini přehrávači od tohoto místa do konce bodu; u ostatních jednání zůstává odkaz na YouTube. Úprava v `jPrepisHtml()` (`content/jednani.html`) a `assets/styles.css`.

2. prosince 2026 (Jednání — mini přehrávač mp3, úprava). Přehrávač nahrazuje odkaz „Audio“ na místě a ve stejné velikosti (na kartě 151×40 px jako tlačítko, u bodu jako textový odkaz). Průběh je šedé pozadí černého bloku (bez samostatného ukazatele), pauza je animovaná ikona vlny, za ikonou je délka klipu. Odkaz u bodu hraje jen úsek bodu (`data-t` až `data-t` + délka projednávání) a jeho text je délka klipu („Audio 3:48“); na kartě hraje celé mp3. Opravena chyba, kdy starý přehrávač při přepnutí zavřel nový.

2. prosince 2026 (Jednání — mini přehrávač mp3). Klik na „Audio (mp3)“ na kartě jednání i na „Audio h:mm:ss“ u bodu spustí zvuk přímo na stránce: za odkazem se objeví černý zaoblený blok (play/pause, ukazatel pozice cca 100 px, zavřít). Hraje vždy jen jeden; Ctrl/Cmd/prostřední klik otevře mp3 jako dřív; při chybě načtení nabídne odkaz na otevření mp3 zvlášť. Kód `jAudioOtevri()` v `content/jednani.html`, styly `.audio-mini` v `assets/styles.css`.

2. prosince 2026 (Jednání — mp3 záznamy zastupitelstva). Z `mesto-pecky.usneseni.cz/verejne/?type=zastupitelstvo` doplněn `links.audio` u 41 zasedání (1/2021 až 8/2026; ZM 9/2026 a 3/2026 zvukový záznam na usneseni.cz nemají), všech 41 souborů ověřeno (HTTP 200, audio/mpeg). Odkaz „Audio h:mm:ss“ u bodu se zobrazuje jen u 18 jednání s `audio_offset: 0` v `jednani/pecky-jednani.json`: u nich se délka mp3 a konec titulků videa liší nejvýš o 30 s, takže čas bodu ve videu platí i pro zvuk. U ostatních (např. 11. 9. 2024, 13. 11. 2024, 18. 12. 2024, 2. 4. 2025 se rozdíl blíží 100–300 s) je u bodu bez odkazu; u starších bez titulků nelze posun ověřit.

2. prosince 2026 (Jednání — zvukový záznam). ZM 8/2026: do `jednani/pecky-jednani.json` doplněn odkaz na mp3 (`links.audio`, 77 minut, délka odpovídá videu na YouTube), v `content/jednani.html` u karty jednání chip „Audio (mp3)“ za chipem Video a v rozbaleném bodu odkaz „Audio h:mm:ss“ za Textovým přepisem (mp3 s `#t=<sekundy>`, čas shodný s videem). Chip i odkaz se zobrazí jen u přímého odkazu na mp3, zástupné adresy u starších jednání se ignorují. Styly v `assets/styles.css`.

2. prosince 2026 (Jednání — kontrola usneseni.cz). Nové jednání nepřibylo: Rada 43/2026 (30. 11.) a ZM 9/2026 (25. 11.) mají na webu stále jen Pozvánku. Termíny 29 otevřených usnesení: 3 nově ukončená (UR-350, UR-351, UR-353 z RM 41/2026, ukončeno 30. 11. 2026) → `usneseni/terminy-stazene.json`, `usneseni/terminy.json`. Přepisy záznamů beze změny (0 nových), vložení videí beze změny (35 videí, u 27 zakázáno). Přegenerován Kalendář (`kalendar/udalosti.json`, `.ics`, Google), Docházka, Prostory (23 prostorů, 94 událostí).

2. prosince 2026 (Usnesení + Jednání — šířka textu). Text v šedém bloku usnesení má max. šířku 65 znaků a je zarovnaný na střed bloku (sdílené `.res-telo` v `assets/styles.css`, platí v Jednání i Usnesení).

2. prosince 2026 (Usnesení — rozbalování). Odkaz „Rozbalit“ / „Sbalit“ z detailu karty odstraněn (karta se přepíná klikem), u „Rozbalit vše“ / „Sbalit vše“ nad kartami je ikona expand all / collapse all. `content/usneseni.html`, `usneseni/README.md`.

2. prosince 2026 (Usnesení — hlasování jako řádky s avatary). Zastupitelstvo: řádky „10 pro“, „5 proti“, „5 zdrželi se / nepřítomní“ s avatary na stejném řádku (nepřítomní průhlední), souhrn nad výsledkem zrušen. Rada: jeden řádek „5 pro, 0 proti, 1 se zdržel“ s avatary účasti. Při neshodě údajů poznámka (57 usnesení z 10 jednání). `assets/helpers.js`, `assets/styles.css`, `content/usneseni.html`, `usneseni/README.md`.

2. prosince 2026 (Usnesení — avatary podle hlasování). V kartě usnesení jsou avatary rozdělené na Pro / Proti / Zdrželi se / Nehlasovali / Nepřítomni a na začátku hlasování je řádek počtů („7 pro, 6 proti“). U rady jen při jednomyslném hlasování všech přítomných. `assets/helpers.js`, `assets/styles.css`, `content/usneseni.html`, `usneseni/README.md`.

1. prosince 2026 (Jednání — znění hlášky). Hláška u bodu bez důvodové zprávy zní „⚠️ Tento bod nemá žádný zápis“. `content/jednani.html`, `jednani/README.md`.

1. prosince 2026 (Jednání — odkaz na video podle přepisu). U bodů, které nemají údaj k videu ze zápisu, ale mají textový přepis (ZM 9/2026), je před odkazem na přepis „Video h:mm:ss“ s časem podle přepisu. Údaj ze zápisu má vždy přednost. `content/jednani.html`, `jednani/scripts/prepisy-po-bodech.py`, `jednani/prepisy/body/zacatky.json`, `jednani/README.md`.

1. prosince 2026 (Jednání — ikona u hlášky). Před „Tento bod nemá žádný popis“ je ⚠️. `content/jednani.html`, `jednani/README.md`.

1. prosince 2026 (Jednání — hláška o chybějícím popisu). „Tento bod nemá žádný popis“ se ukazuje u každého rozbaleného bodu bez důvodové zprávy, i když má usnesení nebo textový přepis. `content/jednani.html`, `jednani/README.md`.

1. prosince 2026 (Jednání — čára nad řádkem bodu). Nad řádkem „Jednalo se …“ v rozbaleném bodu je vodorovná čára. `assets/styles.css`, `jednani/README.md`.

1. prosince 2026 (Jednání — odkaz na video a černý přepis). Chip „Video“ u rozbaleného bodu nahradil textový odkaz „Video h:mm:ss“ s ikonou YouTube a časem začátku bodu. Blok s textovým přepisem má černé pozadí. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

1. prosince 2026 (Jednání — řádky pod rozbaleným bodem). Chip „Video“ se přesunul z řádku s předkladatelem před odkaz „Textový přepis“. Tečky a počet usnesení jsou na samostatném dalším řádku. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

1. prosince 2026 (Jednání — přepis po bodech u ZM 8/2026). Textový přepis mají i všechny body ustavujícího zasedání 4. 11. 2026 (17 bodů); začátky odpovídají pozicím bodů ve videu ze zápisu. Časy v přepisu mají před sebou ikonu YouTube. `jednani/prepisy-body.json`, `jednani/prepisy/body/`, `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

1. prosince 2026 (Jednání — textový přepis u bodů, zkouška na ZM 9/2026). Rozbalený bod má odkaz „Textový přepis“, který ukáže a skryje strojový přepis jen k tomuto bodu, s časy vedoucími na YouTube. Začátky 18 bodů jsou určené podle ohlášení předsedajícího; text po rozloučení je vypuštěn. Body jde rozbalit, i když zápis ještě není. `jednani/prepisy-body.json`, `jednani/scripts/prepisy-po-bodech.py`, `jednani/prepisy/body/`, `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

1. prosince 2026 (Jednání — opravy přepisů v pravidelné kontrole). `youtube-prepisy.py` po stažení spouští `opravit-prepisy.py` na přepisy bez opravené verze. Upraven krok 7b v `jednani/automation-kontrola-usneseni-cz.md`, skill `DoPecek-jednani-check` a `jednani/README.md`.

1. prosince 2026 (Jednání — opravy všech přepisů). `opravit-prepisy.py` spuštěn na všech 25 přepisech. Po kontrole oprav jmen upraven: nemění platné pády a mluvené tvary, zvládá pohybné e (Moravec), podle 1. pádu křestního jména volí 1. pád příjmení a při nesedícím rodu opravu jen navrhne. Na webu se nic nezměnilo.

1. prosince 2026 (Jednání — chybějící body programu). U čtyř jednání rady stránka vypisovala usnesení pod programem jako nepřiřazená (16 usnesení), protože v `jednani/pecky-jednani.json` chyběly body programu. Podle zápisů doplněno 17 bodů: RM 33/2026 body 10–12 (doplněné až na jednání), RM 9/2025 bod 7, RM 12/2021 bod 2 (zápis pro něj nemá vlastní nadpis, proto bez předkladatele a délky) a RM 11/2021 body 2–13; `meta.agenda_items_count` 4309 → 4326. Do `jednani/automation-kontrola-usneseni-cz.md` přibylo porovnání programu se zápisem.

1. prosince 2026 (Usnesení — rozbalit vše). Na konci řádku s nadpisem jednání je „Rozbalit vše“ / „Sbalit vše“. Přepínač v kartě se jmenuje „Rozbalit“ / „Sbalit“. `content/usneseni.html`, `usneseni/README.md`.

1. prosince 2026 (Jednání — řádek „Zdroj“ pod jednáním). Odkaz „Zápis“ u rady a zastupitelstva se jmenuje podle jednání („Rada 42/2026“). Šipky „↗“ nahradila ikona odkazu ven z Usnesení a řádek má od kraje karty stejné odsazení jako datum nahoře. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

1. prosince 2026 (Jednání — opravy přepisů). Přidán `jednani/scripts/opravit-prepisy.py` a slovník `jednani/prepisy-opravy.json`: opravují zjevné chyby a zkomolená příjmení podle adresáře osob. Pro ZM 25. 11. 2026 vznikla opravená verze se seznamem změn v `jednani/prepisy/opravene/`; surové přepisy se nemění. Popis v `jednani/README.md`. Na webu se nic nezměnilo.

1. prosince 2026 (Jednání — přepisy v pravidelné kontrole). Do `jednani/automation-kontrola-usneseni-cz.md` přibyl krok 7b a do skillu `DoPecek-jednani-check` odkaz na něj: při každé kontrole se stáhnou chybějící přepisy z YouTube. `youtube-prepisy.py` přeskakuje dnešní a budoucí jednání a 10 starších záznamů bez titulků; upraveno i `jednani/README.md`.

1. prosince 2026 (Jednání — přepisy záznamů zastupitelstva). Z automatických titulků YouTube je staženo 25 přepisů z 35 videí; 10 záznamů titulky nemá. Přidány `jednani/prepisy/` (text a zdrojová data) a `jednani/scripts/youtube-prepisy.py`, postup je v `jednani/README.md`. Na webu se nic nezměnilo.

1. prosince 2026 (Jednání — délka schůze pod „Stručně“). Řádek „schůze trvala: … · přijato N usnesení“ se u rozbaleného jednání přesunul ze záhlaví pod body bloku „Stručně“. U jednání bez tohoto bloku zůstává pod avatary. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

1. prosince 2026 (Jednání — délka schůze vlevo na mobilu). Řádek „schůze trvala: … · přijato N usnesení“ pod avatary rozbaleného jednání je na úzké obrazovce zarovnaný vlevo, stejně jako avatary; od 768 px zůstává vpravo. `assets/styles.css`, `jednani/README.md`.

1. prosince 2026 (Usnesení — lišta na mobilu a název filtru). Na užším okně je odkaz „Seznam jednání“ v přilepené liště na řádku s filtrem a seznam se otevírá pod ní. Zaškrtávátko se jmenuje „Jen důležité“ (dál zapnuté, skrývá totéž). `content/usneseni.html`, `usneseni/README.md`.

1. prosince 2026 (Usnesení — datum a název jednání). Nadpisy jednání mají datum ve tvaru „pondělí, 23. listopadu“, letopočet jen u starších let. Na kartě je před číslem usnesení krátký název jednání („Rada 42“). `content/usneseni.html`, `usneseni/README.md`.

1. prosince 2026 (Usnesení — seznam jednání). Vlevo od výpisu přibyl boční panel se seznamem jednání po rocích; zvýrazňuje aktuální jednání a klikem na něj přejde. Na úzkém okně je to sbalovací blok. `content/usneseni.html`, `usneseni/README.md`.

1. prosince 2026 (Usnesení — svislý výpis). Zrušený vodorovný posun: jednání i karty jsou pod sebou. Nad kartami každého jednání je přilepený nadpis se stářím a datem; společný nadpis se šipkami a listování klávesami zmizely. `content/usneseni.html`, `usneseni/README.md`.

1. prosince 2026 (Usnesení — rámečky karet). Bloky jednání nemají barevné pozadí; každá karta má rámeček v barvě orgánu (rada bordó, zastupitelstvo cyan). `content/usneseni.html`, `usneseni/README.md`.

1. prosince 2026 (Usnesení — bez záhlaví bloku). Z barevného bloku jednání zmizel řádek se stářím a datem; údaj je v nadpisu nad výpisem. `content/usneseni.html`, `usneseni/README.md`.

1. prosince 2026 (Usnesení — nadpis nad výpisem). Místo „Poslední usnesení“ je v nadpisu stáří slovy a datum jednání vybrané karty; mění se při listování. `content/usneseni.html`, `usneseni/README.md`.

1. prosince 2026 (Usnesení — video u bodu). Ze záhlaví bloku jednání zmizely štítky „Video“ a „Ustavující zasedání“. V rozbalené kartě je vpravo od předkladatele chip „Video“ s odkazem na začátek bodu na YouTube; funkce se přesunula do sdíleného kódu. `content/usneseni.html`, `content/jednani.html`, `assets/helpers.js`, `assets/styles.css`, `usneseni/README.md`.

1. prosince 2026 (Nové akce ze sociálních sítí — 18 nových termínů z programu Pramínku, běh úplný s mezerami). Zdroje po lhůtě (29) projity, po běhu žádný nezbývá; Události znovu ověřeny u facebookových stránek a skupin v seznamu, jediná nadcházející je Okřídlená svatba 1. 12., už zapsaná. U účtů s denní kontrolou se četly jen nejnovější příspěvky zobrazené po otevření profilu a první dlaždice fotek, u účtů s třídenní lhůtou (Pramínek, NAŠE PEČKY, AFK, ZŠ, železniční modeláři) nejnovější příspěvky. Instagram, YouTube a účty s týdenní lhůtou byly (mimo Události) ve lhůtě a nečetly se. Nově zapsáno z plakátu „Prosinec v komunitním centru“, který Pramínek zveřejnil 30. 11. v 17:21, 18 záznamů: Švadlenka (1. 12.), jóga (6 termínů 2.–20. 12.), hravé muzicírování (3., 10. a 17. 12.), filatelistický kroužek (8. 12.), ukulele (10. 12.), komunitní kavárna (13. 12.), Mozek jako appka pro děti (14. 12.), adventní zpívání (17. 12.), Betlémské světlo v Dobřichově (20. 12.), Tříkrálový koncert (3. 1. 2027) a tříkrálové koledování (9.–10. 1. 2027). Termíny jógy a muzicírování jsou dopočtené z pravidelného času do vánočních prázdnin. U Betlémského světla, koncertu a koledování je pořadatel převzatý z toho, že jde o program Pramínku. Generátor hlásí možnou duplicitu Mozek jako appka (15:00) a Mozkový jogging (14. 12. 16:00); plakát je uvádí jako dva bloky, zůstaly zvlášť. Doklad plakátu doplněn k Vertěpu a Mozkovému joggingu. K termínům Zálesáků, Hrátek s batolátky a sbírce Krabice od bot se nepřidával. Vynechány: dílničky a bazárek v Cerhenicích (3. 12.) a talk show v kině v Nymburce (4. 12.) jako akce mimo Pečky, sbírka pro stanici Huslík (ZŠ) a vánoční dárky (NAŠE PEČKY) bez data. Změny provozu ani zrušené budoucí akce nenalezeny. Aktuality města (2 strany) a kalendář města (`pecky.cz/default/events`, 8 položek od 1. 12., všechny zapsané): beze změny. Sportovní hala (1.–31. 12., 93 rezervací): nové AFK Pečky 6. 12. 13:00–15:00 (potvrzeno) a 12. 12. 12:00–15:00 (nepotvrzeno), Basket U11 6. 12. nově do 12:45 místo 11:30, nově potvrzeno 14 rezervací mezi 12. a 20. 12. Mezery: obsah záložky Události se nevykreslil u Pečeckých služeb, Siňority a ZŠ Pečky; prázdný výstup vrátily i Wok, U Marka, Hasiči, školní jídelna a profily 100057698946750, 100063838821152, 100064156623836 a 61568955311869. Odkazy mimo sociální sítě (rezervační systém FitPečky, `tsld.cz/adell`) se neprocházely. `kalendar/akce.json`: 18 nových záznamů a 2 doklady; `kalendar/sportovni-hala.json`: změny rezervací; `kalendar/udalosti.json`, `kalendar.ics`, `posledni-pridane.json` přegenerovány a Google Kalendář synchronizován (20 založeno, 15 upraveno); `kalendar/nove-akce-stav.json`: data kontrol a značky fotek; `README.md`: řádek Kalendář.

1. prosince 2026 (Usnesení — bez paty bloku jednání). Pod kartami zrušený odkaz „Všechny body jednání“ a ikona sdílení jednání; upravená věta o odkazech v bloku „Zdroje dat“. `content/usneseni.html`, `usneseni/README.md`.

1. prosince 2026 (Usnesení — účast v kartě, bez názvu jednání). Avatary účasti se přesunuly ze záhlaví bloku jednání do karty usnesení pod hlasování, s popiskem „Účast na jednání“. Blok jednání nemá nadpis s názvem, zůstalo stáří, datum a štítky. `content/usneseni.html`, `assets/helpers.js`, `assets/styles.css`, `usneseni/README.md`.

1. prosince 2026 (Usnesení, Jednání — termín „ihned“). U usnesení s termínem „ihned“ se blok „Termín“ včetně řádku „Ukončeno“ nezobrazuje. „Zodpovídá“ zůstává. `assets/helpers.js`, README obou sekcí.

1. prosince 2026 (Usnesení — nadpisy bodů). Název bodu je tučně na všech kartách, i u organizačních (nedůležitých) bodů. `content/usneseni.html`, `usneseni/README.md`.

1. prosince 2026 (Usnesení — zdvojené nepřijaté návrhy). Čtyři nepřijaté návrhy rady (21. 9., 19. 10., 2. 11. a 9. 11. 2026) byly ve výpisu dvakrát: z archivu a z dat Jednání. Teď má každý jednu kartu s textem návrhu. `content/usneseni.html`, `usneseni/README.md`.

1. prosince 2026 (Jednání — text u zakázaného videa). Z věty u videa, které tady nejde přehrát, vypadlo „jako jeho vlastník“. `content/jednani.html`.

1. prosince 2026 (Usnesení — štítek vždy viditelný). Štítek výsledku je pod šedým blokem vidět i na sbalené kartě. Štítek „Nepřijato“ v hlavičce karty zrušen. `assets/helpers.js`, `content/usneseni.html`, `usneseni/README.md`.

1. prosince 2026 (Jednání, Usnesení — štítek a hlasy pod textem). Pod šedým blokem s textem je nově malý štítek výsledku, pak hlasování, „Zodpovídá“ s termínem a zdroj; sbalená karta v Usnesení dál ukazuje jen text. `assets/helpers.js`, `assets/styles.css`, `content/usneseni.html`, README obou sekcí, `CLAUDE.md`.

1. prosince 2026 (Jednání — kontrola komisí a školské rady). `komise-check.py` na pecky.cz ani `skolska-rada-check.py` na webu školy nenašly žádný nový zápis (období 2018–2022 i 2022–2026). Složení komisí se od Lidí liší jen v už zdokumentovaných bodech (Šátková, Vodička, Svatoňková). Obsah beze změny; v `README.md` → „Stav sekcí“ jen nové datum kontroly.

1. prosince 2026 (Usnesení — štítek jen v detailech). Sbalená karta neukazuje štítek výsledku; je vidět po rozbalení. Nepřijatý návrh má nahoře na kartě dál malý štítek „Nepřijato“. `assets/helpers.js`, `content/usneseni.html`, `usneseni/README.md`.

1. prosince 2026 (denní běh Na oběd). U Marka a Siňorita mají nové menu na 1. 12. 2026, přepsané z fotografií na Facebooku (`naobed/data/u-marka-pecky/2026-12.json`, `naobed/data/sinorita-pecky/2026-12.json`, `naobed/menu.json`). U Stříkačky bez nového menu: nejnovější lístek i první příspěvek na profilu jsou z 24. 11., oznámení o dnešním provozu tam není vidět (v `naobed/menu.json` jen datum kontroly). Archiv školní jídelny už dnešek má (přeskočeno). `README.md`: řádek Na oběd.

1. prosince 2026 (Jednání, Usnesení — hlasy nad textem). Hlasování se štítkem výsledku je nově nad šedým blokem s textem usnesení; pod blokem zůstává „Zodpovídá“ s termínem a zdroj. `assets/helpers.js`, `assets/styles.css`, `content/jednani.html`, `content/usneseni.html`, README obou sekcí, `CLAUDE.md`.

1. prosince 2026 (Jednání — chip Video u předkladatele). V rozbaleném bodu je chip „Video“ vpravo na řádku s předkladatelem (dřív za názvem bodu). `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

1. prosince 2026 (Usnesení, Jednání — malý štítek za hlasy). Pod textem usnesení je nově „Zodpovídá“ s termínem, pak hlasování a za ním malý štítek výsledku místo „razítka“. `assets/helpers.js`, `assets/styles.css`, `content/usneseni.html`, README obou sekcí, `CLAUDE.md`.

1. prosince 2026 (Usnesení, Jednání — pořadí pod textem usnesení). Pod štítkem výsledku je nově hlasování a až pod ním „Zodpovídá“ s termínem. Hlasování bez jmen je na jednom řádku. `assets/helpers.js`, `assets/styles.css`, `content/jednani.html`, `content/usneseni.html`, README obou sekcí, `CLAUDE.md`.

1. prosince 2026 (Usnesení, Jednání — návrat štítku výsledku). Štítek výsledku („razítko“) je zpět v detailu usnesení na obou stránkách, nově nad počty hlasů. Sbalená karta v Usnesení ho má pod šedým textem. Malý štítek „Revokováno“ nahoře na kartě i štítek nad textem zamítnutého návrhu v Jednání nahradilo razítko. `assets/helpers.js`, `assets/styles.css`, `content/jednani.html`, `content/usneseni.html`, README obou sekcí, `CLAUDE.md`.

1. prosince 2026 (Jednání, Usnesení — linky bloku s textem). Šedý blok s textem usnesení má nahoře a dole šedou linku. `assets/styles.css`, `content/usneseni.html`, `jednani/README.md`.

1. prosince 2026 (Usnesení — štítek Revokováno). Revokované usnesení má na kartě malý štítek „Revokováno“. `content/usneseni.html`, `usneseni/README.md`.

1. prosince 2026 (Jednání, Usnesení — detail bez razítek). Z detailu usnesení na obou stránkách zmizel štítek výsledku („razítko“); nepřijatý návrh v Jednání má nově nad textem štítek „Nepřijato“. V Jednání sahá šedý blok s textem po okraje karty. `assets/helpers.js`, `assets/styles.css`, `content/jednani.html`, `content/usneseni.html`, README obou sekcí, `CLAUDE.md`.

1. prosince 2026 (Usnesení — detaily karty). Předkladatel je nad nadpisem bodu. Místo „Celý text“ je na konci řádku s číslem „Zobrazit detaily“ / „Skrýt detaily“ a detaily přepíná klik kamkoli do karty. `content/usneseni.html`, `usneseni/README.md`.

1. prosince 2026 (Jednání — předkladatel nad názvem). V rozbaleném bodu je blok „Předkládá:“ nad názvem bodu. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

1. prosince 2026 (Usnesení — sbalená karta; Jednání — vzhled detailu usnesení). Karta ukazuje číslo usnesení, „Celý text“ a text usnesení. Přepínač ukáže i skryje název bodu, předkladatele, celý text, délku projednávání (zarovnanou vlevo) a termín, hlasování a zdroj; karty bez textu usnesení mají tyto údaje vidět vždy. Šedé pozadí má jen text usnesení a čára pod ním je zrušená, v Usnesení i v Jednání. `content/usneseni.html`, `assets/styles.css`, `assets/helpers.js`, `usneseni/README.md`.

1. prosince 2026 (Usnesení — karta). Vybraná karta už nemá žlutý rámeček; výběr dál řídí šipky a adresu. Přepínač „Celý text“ je nad nadpisem bodu, otevřený text a délka projednávání zůstaly na místě. `content/usneseni.html`, `usneseni/README.md`.

1. prosince 2026 (Jednání — odkazy na konkrétní jednání bez filtru). Klik na kartu i kterýkoli jiný odkaz na konkrétní jednání (`/jednani/#rada-RRRR-MM-DD`, i na bod nebo video) otevře detail a filtr nechá na „Vše“ (dřív ho přepnul na typ jednání). Odkazy na filtr (`#rada`, `#zastupitelstvo`…) fungují beze změny. `content/jednani.html`.

1. prosince 2026 (Jednání — blok Stručně). Nadpis „Témata“ v detailu jednání se jmenuje „Stručně“ a na široké obrazovce se levý sloupec při posouvání přilepí. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

1. prosince 2026 (Jednání — přilepené nadpisy). Při posouvání zůstává nahoře název rozbaleného jednání a u rozbaleného bodu i hlavička karty „Program › bod č. X“ se šipkami. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

1. prosince 2026 (Jednání, Usnesení — délka projednávání). V Jednání je řádek s počtem usnesení zarovnaný vlevo a před délkou je „·“. V Jednání i Usnesení se délka píše „Jednalo se 5 min“. `assets/helpers.js`, `assets/styles.css`, `content/jednani.html`, `content/usneseni.html`, README obou sekcí.

1. prosince 2026 (Jednání — nadpisy po měsících). Nadpisy let s počtem jednání nahradily nadpisy měsíců („Listopad 2025“, u letošního roku bez letopočtu). `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

1. prosince 2026 (Jednání — hledání). Lišta hledání se nelepí a odjede s obsahem; v poli je text „Hledat v zápisech z jednání“ (dřív po načtení počet jednání a rok). `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

1. prosince 2026 (Jednání — údaje rozbaleného bodu). Za tečkami je počet („3 usnesení“), před délkou „Jednalo se: “ a chip „Video“ se přesunul za název bodu. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

1. prosince 2026 (Jednání, Usnesení — úvod usnesení bez podbarvení). Úvod věty („Rada města schvaluje“ apod.) je jen tučný, žluté pozadí je zrušené. `assets/styles.css`, `CLAUDE.md`, `jednani/README.md`, `usneseni/README.md`.

1. prosince 2026 (Jednání — avatary a šipka v hlavičce programu). Na úzké obrazovce jsou avatary v záhlaví jednání zarovnané zleva; mezi „Program“ a číslem bodu je šipka „›“. `assets/styles.css`, `jednani/README.md`.

1. prosince 2026 (Jednání, Usnesení — písmo názvu bodu). Název rozbaleného bodu v Jednání je menší (18 px místo 26 px) a stejné patkové polotučné písmo má i název bodu na kartě v Usnesení. `assets/styles.css`, `jednani/README.md`, `usneseni/README.md`.

1. prosince 2026 (Jednání — kratší nadpis programu). Nadpis bílé karty je „Program“ (dřív „Program jednání“). `content/jednani.html`, `jednani/README.md`.

1. prosince 2026 (Jednání — hlavička programu). Při rozbaleném bodu je „Program jednání“ odkazem zpět na celý program a za ním je „bod č. X“; tlačítko „celý program“ je zrušené. Pod hlavičkou karty přibyla čára. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

1. prosince 2026 (Jednání — stálý nadpis programu). Po rozbalení bodu zůstává nadpis bílé karty „Program jednání“ (dřív „Bod č. X“); číslo bodu je před jeho názvem. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

30. listopadu 2026 (Jednání — bez zápisu se body nerozbalují). U jednání bez zápisu je program prostý seznam, body nejde rozbalit. `content/jednani.html`, `jednani/README.md`.

30. listopadu 2026 (Jednání — větší název bodu). Název rozbaleného bodu programu má vzhled nadpisu úrovně h2 (patkové písmo, 26 px, polotučné). `assets/styles.css`, `jednani/README.md`.

30. listopadu 2026 (Jednání — bez PečkyBot shrnutí). Na žádost odstraněn chip „PečkyBot shrnutí“ i zobrazení článku v detailu jednání; blok Shrnutí dál slouží jen PečkyBotovi. `content/jednani.html`, `assets/styles.css`, `scripts/build.py` (data jen s tématy), `CLAUDE.md`, `jednani/README.md`, `jednani/INSTRUKCE-shrnuti-schuzky.md`, řádek ve „Stav sekcí“.

30. listopadu 2026 (Jednání — ikona videa a tlačítko). Na konci řádku bodu zůstala z odkazu na video jen ikona YouTube; v tlačítku „celý program“ je křížek vpravo. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

30. listopadu 2026 (Jednání — odkazy na výbor jen v detailu). Odkazy na jednání finančního a kontrolního výboru u bodu se zprávou výboru se ukazují jen v rozbaleném bodu, obyčejným písmem. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

30. listopadu 2026 (Jednání — kuličky a video). Kuličky usnesení mají mezi sebou 2 px, odkaz na video má ikonu YouTube bez šipky a řádek v rozbaleném bodu je zarovnaný vpravo v pořadí kuličky, délka, video. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

30. listopadu 2026 (Jednání — „Zdroj:“ a video na konci řádku). Před odkazy pod detailem jednání je text „Zdroj:“; odkaz na video u bodu programu stojí na konci řádku. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

30. listopadu 2026 (Jednání — kuličky před délkou). Barevné kuličky usnesení stojí ve výpisu bodů na konci řádku před délkou projednávání. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

30. listopadu 2026 (Jednání — prázdné body a posun na kartu). Rozbalit jde každý bod programu, bez popisu se ukáže „Tento bod nemá žádný popis“. Po rozbalení i sbalení bodu stránka doroluje na začátek karty s programem. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

30. listopadu 2026 (Jednání — řádky bodů). Body programu mají zase odsazení a vodorovné čáry, délka stojí bez závorek na konci řádku a text s počtem usnesení u teček je pryč. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

30. listopadu 2026 (Jednání — jednotné písmo bodů). Body programu mají stejné netučné písmo; dřív byly procedurální netučné a ostatní tučné. Příznak `routine` v datech zůstává pro výběr témat z pozvánky. `content/jednani.html`, `assets/styles.css`, popis v `jednani/scripts/oznac-rutinni-body.py`.

30. listopadu 2026 (Jednání — pořadí v záhlaví). Na úzké obrazovce stojí v záhlaví karty avatary nad chipy; na široké se nic nemění. `content/jednani.html`, `jednani/README.md`.

30. listopadu 2026 (Jednání — informační řádek bodu a usnesení vedle sebe). U rozbaleného bodu stojí počet usnesení, chip s videem a délka projednávání v řádku nad usneseními; víc usnesení se posouvá vodorovně. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

30. listopadu 2026 (Jednání — zvýraznění bloku bodu). Po najetí myší se zvýrazní celý blok bodu programu s malým vodorovným odsazením, název se nepodtrhává a bod otevírá klik kamkoli do bloku. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

30. listopadu 2026 (Jednání — vzhled bodů programu). Název rozbaleného bodu je větší a netučný jako na Usneseních, sbalené body nemají čáry ani odsazení a za tečkami je slovní počet usnesení. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

30. listopadu 2026 (Jednání — řádek bodu programu). Délka a odkaz na video stojí v závorkách přímo za názvem, ikona na konci řádku je zrušena, bod otevírá jeho název (podtržení po najetí). Zavírací tlačítko má text „celý program“. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

30. listopadu 2026 (Jednání — bez čísla u rozbaleného bodu). Rozbalený bod programu neukazuje číslo (je v nadpisu „Bod č. X“) a jeho obsah začíná u levého okraje. `assets/styles.css`, `jednani/README.md`.

30. listopadu 2026 (Jednání — ovládání rozbaleného bodu). Zrušena animace i čáry po sbalených bodech. U rozbaleného bodu je v hlavičce karty „Bod č. X“, šipky na předchozí a další bod a křížek pro zavření. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

30. listopadu 2026 (Jednání — animace bodů programu). Rozbalení a sbalení bodu programu klikem je animované (280 ms), při omezeném pohybu v systému bez animace. `content/jednani.html`, `jednani/README.md`.

30. listopadu 2026 (Jednání — sbalené body jako čáry). Při jednom rozbaleném bodu programu zůstane z každého ostatního jen 2px vodorovná čára. `assets/styles.css`, `content/jednani.html` (komentář), `jednani/README.md`.

30. listopadu 2026 (Jednání — jeden rozbalený bod). V programu jednání jde rozbalit jen jeden bod a ostatní se po tu dobu skryjí; sbalením se vrátí celý program. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

30. listopadu 2026 (Jednání — texty). Nadpis nad tématy je nově jen „Témata“; věta u zakázaného videa je na dvou řádcích, první končí smajlíkem. `content/jednani.html`, `jednani/README.md`.

30. listopadu 2026 (Jednání — zámeček na chipu Video). Chip „Video“ u videa se zakázaným vložením má na konci ikonu zámečku. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

30. listopadu 2026 (Jednání — nadpis nad tématy). Nad výpisem témat v detailu jednání je nadpis „Nejdůležitější témata“ ve stylu „Program jednání“, oba na stejné lince. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

30. listopadu 2026 (Jednání — zakázaná videa bez přehrávače). U videí se zakázaným vložením se místo přehrávače s chybovou hláškou ukazuje jen vysvětlující věta a tlačítko „Přehrát na YouTube“. `content/jednani.html`, `assets/styles.css`; upraveny `jednani/README.md`, `jednani/automation-kontrola-usneseni-cz.md`, popis v `jednani/scripts/video-vlozeni.py`.

30. listopadu 2026 (Jednání — vysvětlení u zakázaných videí). U 27 videí se zakázaným vložením stojí nad přehrávačem vlevo věta, proč tu video přehrát nejde, a odkaz na YouTube. Nový skript `jednani/scripts/video-vlozeni.py` a seznam `jednani/video-vlozeni.json`; `content/jednani.html`, `assets/styles.css`; upraveny `jednani/README.md` a `jednani/automation-kontrola-usneseni-cz.md`.

30. listopadu 2026 (Jednání — video v kartě). Chip „Video“ nahradí témata a program černým blokem s vloženým přehrávačem YouTube (`youtube-nocookie.com`, bez automatického spuštění), odkaz `#…-video`. Zjištěno: u 27 z 35 videí zastupitelstva vlastník vložení nepovoluje. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`, řádek ve „Stav sekcí“.

30. listopadu 2026 (Jednání — údaje pod avatary). Délka schůze a počet usnesení v rozbalené kartě stojí pod avatary, zarovnané vpravo. `content/jednani.html`, `assets/styles.css`, `jednani/README.md`.

30. listopadu 2026 (Jednání — počet usnesení u všech typů). Počet usnesení v záhlaví rozbalené karty se ukazuje i u zastupitelstva, výborů, komisí a školské rady; neuvádí-li zápis hlasování, je to „N usnesení v zápisu“. `content/jednani.html`, `jednani/README.md`.

30. listopadu 2026 (Jednání — počet usnesení v záhlaví). Údaj „přijato N usnesení“ u rady se přesunul z karty programu do záhlaví rozbalené karty za „schůze trvala“. `content/jednani.html`, `assets/styles.css`; upraven `jednani/README.md`.

30. listopadu 2026 (Jednání — délka bodu). U bodů programu zmizel text „bod se projednával“; délka stojí na konci prvního řádku u rozbalovací ikony, odkaz na video pod názvem. `content/jednani.html`, `assets/styles.css`; upraven `jednani/README.md` a řádek ve „Stav sekcí“.

30. listopadu 2026 (Jednání — shrnutí v bílé kartě). PečkyBot shrnutí je v bílé kartě přes celou šířku a po dobu jeho zobrazení se skryjí témata i program. `content/jednani.html`, `assets/styles.css` (společná třída `.jd-karta`); upraveny `jednani/README.md`, `jednani/INSTRUKCE-shrnuti-schuzky.md`, `CLAUDE.md` a řádek ve „Stav sekcí“.

30. listopadu 2026 (Jednání — bez přepínače, stačí chip). Segmented control v detailu jednání zrušen. Chip „PečkyBot shrnutí“ je přepínací: vymění program za shrnutí a zpět (zapnutý je žlutý s křížkem). `content/jednani.html`, `assets/styles.css`; upraveny `jednani/README.md`, `jednani/INSTRUKCE-shrnuti-schuzky.md`, `CLAUDE.md` a řádek ve „Stav sekcí“.

30. listopadu 2026 (Jednání — video na obrázku pro sítě). Na `/jednani/insta.html` je u jednání se záznamem hned pod posledním bodem bílá pilulka s ikonou YouTube a textem „Video z jednání k dispozici“. `content/jednani-insta.html`, `scripts/build.py` (pole `video` v `jednani/insta.json`).

30. listopadu 2026 (Jednání — chip PečkyBot shrnutí). V záhlaví karty se shrnutím je vedle chipu Video chip s avatarem „PečkyBot shrnutí“; rozbalí jednání na Shrnutí a má trvalý odkaz `#…-shrnuti`. `content/jednani.html`, `assets/styles.css`; upraveny `jednani/README.md` a řádek ve „Stav sekcí“.

30. listopadu 2026 (Jednání — přepínač v pravém sloupci). Témata jsou vidět vždy (na počítači v levém sloupci), přepínač je v pravém sloupci a přepíná jen „Program jednání“ a „Shrnutí“; na mobilu stojí pod tématy. `content/jednani.html` (zrušen `jApplyView()`), `assets/styles.css`; upraveny `jednani/README.md`, `jednani/INSTRUKCE-shrnuti-schuzky.md`, `CLAUDE.md` a řádek ve „Stav sekcí“.

30. listopadu 2026 (Jednání — karta programu). Seznam bodů v detailu jednání je v bílé kartě s nadpisem „Program jednání“ a uvnitř má původní barvy. `content/jednani.html`, `assets/styles.css` (zrušena bílá varianta barev programu); upraven `jednani/README.md` a řádek ve „Stav sekcí“.

30. listopadu 2026 (Jednání — dva sloupce v detailu). Od šířky 900 px jsou Témata (sloupec 380 px jako na Domů) a Program vedle sebe pod tabem „Témata a program“; na mobilu zůstávají tři taby. Nad článkem je avatar PečkyBota s nadpisem „PečkyBot shrnutí“. `content/jednani.html` (`jApplyView()`), `assets/styles.css`; upraveny `jednani/README.md`, `CLAUDE.md` a řádek ve „Stav sekcí“.

30. listopadu 2026 (Jednání — pozadí rozbalené karty). Rozbalená karta nemá rámeček, hlavička i detail mají jedno pozadí v barvě jednání jako karty na Domů. `assets/styles.css`: bílý text a ovládání v detailu rady a zastupitelstva, text usnesení a starší dokumenty na bílých panelech. Upraveny `jednani/README.md` a řádek ve „Stav sekcí“.

30. listopadu 2026 (Jednání — taby v detailu jednání). Detail jednání má přepínač Témata (první, jako karta na Domů), Program (dosavadní obsah) a Článek PečkyBota (blok „Shrnutí“, jen u jednání se zápisem). `content/jednani.html`: taby a otevření tabu Program z odkazu na bod. `assets/styles.css`: styl `.jd-tabs`, `.jd-temata`, `.jd-clanek`. `scripts/build.py`: nový `_jednani_detail_json()` → `jednani/detail-shrnuti.json`, vykreslení článku vyčleněno do `_clanek_html()`. Doplněny `CLAUDE.md`, `jednani/README.md`, `jednani/INSTRUKCE-shrnuti-schuzky.md` a řádek ve „Stav sekcí“.

30. listopadu 2026 (Pečecké noviny — úprava perexu). V `content/zpravodaj.html` je text „Vydává město Pečky“ nově odkazem na `/noviny/redakce.html`; v `README.md` přepsán řádek sekce ve „Stav sekcí“.

30. listopadu 2026 (Nové akce ze sociálních sítí — třetí běh v 15:52 na žádost uživatele, bez nové akce). Žádný zdroj nebyl po lhůtě. Znovu ověřeny Události všech 44 facebookových účtů (jediná nadcházející je Okřídlená svatba 1. 12., už zapsaná) a odkazy na první fotky u všech 44; vybrané nové nebo podezřelé dlaždice otevřeny vizuálně (u série z Pramínku a u dvou fotek z Chvalovic jen jedna z každé série). Příspěvky se plošně nečetly, jen nejnovější ve skupině Máme rádi Pečky. Instagram a YouTube byly ve lhůtě a nečetly se. Nová akce pro Kalendář žádná. Plakát Muzikálového koktejlu (13. 2. 2027), který kulturní středisko zveřejnilo odpoledne, patří k už zapsané akci. Nezapsány: „Zabijačkové speciality od 12. 12.“ z plakátu Vinotéky Pečky (nabídka od data bez konce, k rozhodnutí uživatele) a nábor AFK Pečky do mladší přípravky ze skupiny Máme rádi Pečky (pravidelné tréninky bez termínu akce). Změny provozu ani zrušené akce nenalezeny. Aktuality města (2 strany) a kalendář města (4 položky od 30. 11.) beze změny. Sportovní hala: od 11:07 přibyla nepotvrzená rezervace AFK Pečky U8 12. 12. 15:00–16:00, ostatní beze změny (95 rezervací od 30. 11. do 31. 12.). Mezery: obsah Událostí se nevykreslil u Pečeckých služeb, Siňority a ZŠ Pečky; prázdný výstup vrátily i Wok, U Marka, Hasiči, školní jídelna a profily 100057698946750, 100063838821152, 100064156623836 a 61568955311869. `kalendar/akce.json`: doklad kulturního střediska k Muzikálovému koktejlu. `kalendar/sportovni-hala.json`: nová rezervace. `kalendar/nove-akce-stav.json`: nové značky fotek, data kontrol fotek a poznámka, že nejnovější fotka může být už na druhém odkazu.

30. listopadu 2026 (oprava načítání Jednání). Seznam jednání se mohl nenačíst s chybou „relBudouci is not defined“: funkce pro texty o datu byly v `assets/common.js`, který se načítá až na konci stránky, a data mohla dorazit dřív. Se skriptem zpožděným o 12 sekund na zkušebním serveru se chyba zopakovala. `relDatum()` a `relBudouci()` jsou nově v `assets/datum.js`, který `templates/page.html` načítá v hlavičce, takže se po přegenerování změnily všechny stránky. Chybová hláška navíc zůstávala skrytá; v Jednání, Usnesení a Pečeckých novinách se teď po chybě zobrazí (`content/jednani.html`, `content/usneseni.html`, `content/zpravodaj.html`). Doplněno pravidlo v `CLAUDE.md`.

30. listopadu 2026 (stav zápisu u dnešního jednání a „minulý týden“). Na žádost uživatele ukazují stav „Zápis zatím není k dispozici“ i dnešní jednání bez zápisu, na Domů i v Jednání (`scripts/build.py`, `content/jednani.html`). U data starého 8–13 dní se všude místo počtu dní píše „minulý týden“: pravidlo je v `relDatum()` (`assets/common.js`) a v záložní `_rel_minule()` (`scripts/build.py`) a zapsané v `CLAUDE.md`. Vlastní varianty v Usnesení („před týdnem“), v pruhu o proběhlém zastupitelstvu a v hlášce o chybějícím menu (`content/naobed.html`) teď berou text odtud.

30. listopadu 2026 (čas u dnešního jednání). Na žádost uživatele je v den konání v záhlaví karty u stáří i čas jednání („Dnes, 15:00“), a to na Domů, v Jednání i v Usnesení (pokud ho data o jednání mají). Stáří nad názvem teď začíná velkým písmenem. Upraveno v `scripts/build.py`, `content/jednani.html`, `content/usneseni.html`, `assets/styles.css` a `assets/common.js`, popsáno v README tří sekcí.

30. listopadu 2026 (datum nad názvem i na Domů a v Usnesení). Na žádost uživatele mají stejné pořadí jako Jednání i karty posledních jednání na Domů a záhlaví bloků v Usnesení: nahoře stáří a datum jako obyčejný text, pod nimi název. Na Domů zmizelo žluté podbarvení u „dnes“, v Usnesení štítek se stářím a černý štítek s datem. Upraveno v `scripts/build.py`, `content/usneseni.html` a `assets/styles.css`, popsáno v `domu/README.md`, `usneseni/README.md` a `jednani/README.md`.

30. listopadu 2026 (datum nad názvem v kartě jednání). Na žádost uživatele je v sekci Jednání v záhlaví karty nejdřív stáří a datum a pod nimi název jednání; „dnes“ a další údaje o stáří už nejsou ve žlutém štítku, ale jako obyčejný text. Upraveno v `content/jednani.html` (`jKartaChipy()`, pořadí v obou šablonách karet), v `assets/styles.css` (nová třída `.meeting-rel` místo pravidel pro štítky) a popsáno v `jednani/README.md`. Karty na Domů se neměnily.

30. listopadu 2026 (funkce v bublině a profil Niny Vlčkové). Na žádost uživatele ukazuje bublina u jména předkladatele funkci osoby (`assets/helpers.js` `jSetFunkce`, `content/jednani.html`, `content/usneseni.html`, kde se nově načítá `lide/affiliations.json`): aktuální hlavní funkci, u skončené „Dříve: …“, u neznámého konce „(konec neznámý)“. Nejde o funkci v den jednání. `lide/people.json`, `lide/affiliations.json`, `lide/sources.json`: nový profil Niny Vlčkové (referentka odboru investic a rozvoje podle zápisu rady 29. 9. 2025) s poznámkou, že možná jde o Ninu Husovou, což není ověřené; profily nejsou sloučené. `lide/README.md`: upravena starší poznámka.

30. listopadu 2026 (odkaz na profil předkladatele). Na žádost uživatele vede v Jednání i na Usnesení jméno u „Předkládá:“ na profil osoby v Lidech (`assets/helpers.js`, `content/jednani.html`, `content/usneseni.html`, `assets/styles.css`). U shodných jmen se odkazuje na profil, který má fotku (stejný jako u avataru). Bez profilu a tedy bez odkazu je jen Nina Vlčková. Jména u „Zodpovídá“ se neodkazují.

30. listopadu 2026 (Kalendář: prodej vánočních kaprů, na žádost uživatele). Přidána 1 akce: Prodej vánočních kaprů před vinotékou, 21.–23. 12. 2026, 9:00–17:00, z plakátu Vinotéky Pečky z 28. 11. Dnešní ranní běh ji vynechal jako prodejní nabídku. `kalendar/akce.json`: nový záznam; `kalendar/udalosti.json`, `kalendar.ics`, `posledni-pridane.json` přegenerovány a Google Kalendář synchronizován. `sources.json`: Vinotéka Pečky má stav „ověřeno“. Kalendář města `pecky.cz/default/events`: od 30. 11. 4 položky, všechny už zapsané.

30. listopadu 2026 (Na oběd — další kontrola ve 12:03 na žádost uživatele). Siňorita mezitím zveřejnila lístek na 30. 11. 2026: přepsán z fotografie na Facebooku do `naobed/data/sinorita-pecky/2026-11.json`, `naobed/menu.json` ukazuje tento den. U Stříkačky má nejnovější příspěvek i lístek z 24. 11. a oznámení o dnešním provozu na profilu nenalezeno; v `naobed/menu.json` jen datum kontroly. U Marka a školní jídelna už dnešní lístek měly (přeskočeno). `README.md`: řádek Na oběd.

30. listopadu 2026 (Nové akce ze sociálních sítí — opakovaný běh v 11:07, bez nové akce). Žádný zdroj nebyl po lhůtě (ranní běh), takže se znovu ověřily jen Události všech 44 facebookových účtů (jediná nadcházející je Okřídlená svatba 1. 12., už zapsaná), první dlaždice fotek 8 účtů s denní kontrolou, Aktuality města (2 strany), kalendář města a sportovní hala. Příspěvky se plošně znovu nečetly: z profilů účtů s denní kontrolou jen to, co bylo vidět na prvním zobrazení, a ve skupině Máme rádi Pečky nejnovější příspěvek. Instagram, YouTube a ostatní zdroje byly ve lhůtě a nečetly se. Nová akce pro Kalendář žádná, změny provozu ani zrušené akce nenalezeny. Aktuality města, kalendář města i hala (30. 11. – 31. 12., 94 rezervací) beze změny. Mezery: obsah Událostí se nevykreslil u Pečeckých služeb, Siňority a ZŠ Pečky; prázdný výstup vrátily i Wok, U Marka, Hasiči, školní jídelna a profily 100057698946750, 100063838821152, 100064156623836 a 61568955311869. Siňorita má mezi fotkami lístek na 30. 11. 2026 (do Na oběd se v tomto běhu nezapisoval). `kalendar/akce.json`: k Mikulášskému průvodu (6. 12.) doplněn doklad, příspěvek s plakátem ve skupině Máme rádi Pečky z 30. 11.; čas ani místo se nemění. `kalendar/nove-akce-stav.json`: nové značky fotek Siňority a skupiny Máme rádi Pečky.

30. listopadu 2026 (Na oběd — opakovaná kontrola v 10:05, beze změny). U Marka a školní jídelna už dnešní lístek měly (přeskočeno). Siňorita: nejnovější příspěvek z 24. 11. s lístkem na 25. 11.; U Stříkačky: nejnovější příspěvek a lístek z 24. 11. Oznámení o dnešním provozu nenalezeno ani u jedné. `naobed/` i `README.md` beze změny (data kontroly už byla dnešní).

30. listopadu 2026 (Nové akce ze sociálních sítí — úplný běh s mezerami). Projito všech 56 zdrojů po lhůtě podle `kalendar/nove-akce-stav.json`: příspěvky 8 účtů s denní kontrolou (u části jen nejnovější viditelné), fotky účtů s denní kontrolou (u skupiny Máme rádi Pečky vizuálně dva nové obrázky, u ostatních podle první dlaždice), fotky 22 účtů s týdenní lhůtou vizuálně a 8 instagramových účtů. Události ověřeny u facebookových stránek a skupin v seznamu; jediná nadcházející je Okřídlená svatba 1. 12., už zapsaná. Nová akce pro Kalendář žádná. Mimo Pečky vynechány noc otevřených dveří SPŠS a JŠ Kolín (4. 12.) a zabijačkové hody v Hrádku nad Nisou (1. 12.), jako prodejní nabídka prodej vánočních kaprů před vinotékou (21.–23. 12.) a zabijačkové speciality (od 12. 12.). Změny provozu ani zrušené budoucí akce nenalezeny. Aktuality města (2 strany) a kalendář města (`pecky.cz/default/events`, 4 položky od 30. 11.): beze změny. Sportovní hala: od 30. 11. do 31. 12. beze změny (94 rezervací), shodují se i rezervace od 23. 11. (celkem 116); pozdější než rozsah souboru se nezapisovaly. Mezery: obsah záložky Události se nevykreslil u Pečeckých služeb, Siňority a ZŠ Pečky; bez záložky Události (nebo s prázdným výstupem) jsou U Marka, Wok, Hasiči, školní jídelna, Samer Kebab, Vinotéka, Western Saloon a Zabijačkové speciality. `kalendar/nove-akce-stav.json`: posunuta data kontrol a značky fotek. `kalendar/sportovni-hala.json`: jen datum stažení. `README.md`: datum kontroly řádku Kalendář. `kalendar/akce.json` beze změny.

30. listopadu 2026 (párování Minaříková – Dvořáková). Prověřeno na žádost uživatele (jedna osoba, změna jména po sňatku): účast na Radě, Zastupitelstvu, kontrolním výboru a školské radě se na stránce osoby páruje. Chyběla jen na kartě kandidátky na stránce voleb 2018: `scripts/build.py` (`_lide_podle_jmena`) teď hledá i dřívější příjmení, karta má fotku a odkaz na profil; `content/volby2018.html` odkazuje přímo na `/lide/dvorakovai.html`.

30. listopadu 2026 (profily předkladatelů). Na žádost uživatele zkontrolováno, zda mají předkladatelé bodů jednání profil v Lidech. `lide/people.json` a `lide/affiliations.json`: nové osoby Ing. Vladimír Šeda (zaměstnanec odboru správy majetku, zařazení potvrdil uživatel) a Petra Kutová (investiční technik, doloženo v zápisech 2022–2024); Ing. Pavlu Krejčímu ml. přibyla funkce investičního technika (zápisy 2016–2021, ztotožnění potvrdil uživatel). `lide/sources.json`: 5 zápisů rady. `assets/helpers.js` (`jPeopleByKey`), `content/absence.html`, `content/odpracovano.html`: fotka se páruje i pod dřívějším příjmením (Iveta Minaříková). Nina Vlčková profil nedostala: není potvrzeno, zda je to Nina Husová, která v Lidech je. Zjištěno, že u 4 bodů chybí v datech webu předkladatel, přestože ho zápis uvádí (29. 1. 2024, 14. 10. 2024, 3. 3. 2025, 12. 5. 2025); neopraveno.

30. listopadu 2026 (denní menu). U Marka: lístek na 30. 11. 2026 přepsán z fotografie na Facebooku do `naobed/data/u-marka-pecky/2026-11.json`, `naobed/menu.json` ukazuje tento den. Siňorita (poslední lístek na 25. 11.) a U Stříkačky (24. 11.) dnešní menu nezveřejnily, nejnovější příspěvek na jejich profilu je z 24. 11. a oznámení o zavření v něm není; v `naobed/menu.json` jen datum kontroly. Školní jídelna už dnešní den v archivu měla, beze změny.

30. listopadu 2026 (karty ve výpisu Lidé). Na žádost uživatele má výpis nejvýš 3 karty na řádek (`assets/styles.css`, `.card-grid--lide`; na užších šířkách 2 a 1) a pod jménem jen nejdůležitější funkci místo všech (`content/lide.html`, `lMainRoleLabel`). Mandát zastupitele má na kartě přednost před vedením organizace nebo spolku; časová osa na stránce osoby se nemění. `lide/README.md` a `lide/SPEC.md` popis doplněn.

30. listopadu 2026 (kontrola sociálních sítí). `content/owebu.html`: přečtené všechny účty ze seznamu (Facebook, Instagram, YouTube). Počty: Pravoslavná obec 409 → 412, Pramínek 930 → 931, Samer Kebab 800 → 801, skupina Hospůdka Velké Chvalovice 629 → 628, skupina NAŠE PEČKY - komunita 555 → 557, Nejen kavárna u Radu (IG) 527 → 528, Pečky NEXT (IG) 158 → 159, Pečky srdcem 136 → 141; nová data posledních příspěvků a videa (4. 11. → 25. 11.). Odstraněny dva dvojmo uvedené řádky (Western Saloon na Facebooku a Asia&Wok). U Asia&Wok datum posledního příspěvku nejde přečíst; u streetpeopleofpecky zůstává 27. 8., nejnovější z prvních pěti dlaždic je 22. 8. `jednani/pecky-jednani.json`: k ZM 9/2026 doplněn odkaz `youtube` (u zasedání byl jen odkaz na živý přenos, který skript zhlédnutí nečte). `content/youtube.html`: 35 záznamů, 10 567 zhlédnutí (dřív 34, 10 103). Monitoring Facebooku města: listopad doplněn o 8 příspěvků (16 → 24, z toho dva z 18. 11., které v dřívějším stažení chyběly) a o nové počty reakcí (`content/fbmonitoring.html`). `scripts/build.py`: `lastmod` stránek youtube a fbmonitoring. Akce pro Kalendář se v tomto běhu nehledaly (samostatný skill `DoPecek-nove-akce-check`).

29. listopadu 2026 (výčty parcel u starších jednání). Odkazy do katastru v textech starších jednání mají i další čísla ve výčtu („parc. č. 1462/1, 1462/2 a 1462/3“). `jednani/parcely-starsi.json`: 836 → 1014 odkazů v dvojicích jednání a číslo, v 73 jednáních přírůstek, z toho u 67 odkazů katastr odvozený z kontextu; žádný dřívější odkaz nezmizel ani se nezměnil (`jednani/parcely-pozemky.json` a `jednani/parcely-neexistuje.json` doplněny z dohledávání v RUIAN). Upraveno `jednani/scripts/update-pozemky.py`, `content/jednani.html`, `jednani/automation-katastr-parcely.md` a „Stav sekcí“.

29. listopadu 2026 (samostatná stránka osoby). Na žádost uživatele má každá osoba stránku `/lide/<id>.html`. `scripts/build.py` (`build_osoby`) je generuje ze šablony `content/osoba.html` s vlastním titulkem, popisem a náhledem; u cenzurovaných příjmení je jen iniciála a stránka má `noindex`. Vykreslení a účast na jednáních přešly do `assets/osoba.js`, `pcDetailHtml` v `assets/helpers.js` umí podobu pro samostatnou stránku a jméno v rozbalené vizitce na ni odkazuje. `content/lide.html`: kartička je odkaz, `#lide/osoba/{id}` přesměruje; stará id mají přesměrovací stránky. Odkazy ve Volbách, Redakci novin a v buildu vedou na nové adresy; styly v `assets/styles.css`. Upravena dokumentace (`lide/README.md`, `lide/SPEC.md`, `jednani/README.md`, `CLAUDE.md`). Po připomínce uživatele stránka osoby vypadá jako vyskakovací okno: bez hlavičky a patičky, šedé pozadí bez karty a tlačítko „Zavřít“ (krok zpět, jinak Lidé; i Esc). Poznámku „podle volebních podkladů daného roku“ u povolání nahradila ikonka „?“ s podrobnější vysvětlivkou a zdroji (`assets/helpers.js`, `assets/styles.css`). Kontakty ve vizitce jsou tlačítka, úvodní odstavec má větší písmo a odstavce na stránce osoby jsou od šířky 601 px zarovnané pod jméno.

29. listopadu 2026 (odkazy na parcely ve výčtech). Web i skript berou jako parcelu i další čísla s lomítkem navazující čárkou nebo „a“ („parc. 355 a 342/37“); v textu jmenujícím víc katastrů se čísla z výčtu vynechávají. `jednani/parcely-odkazy.json`: 170 → 211 čísel, žádný dřívější odkaz nezmizel ani se nezměnil (`jednani/parcely-pozemky.json` doplněno o dohledaná ID). Odkazy na parcely jsou nově i v textu usnesení v Jednání. Upraveno `assets/helpers.js`, `jednani/scripts/update-pozemky.py`, `scripts/build.py`, `jednani/automation-katastr-parcely.md` a „Stav sekcí“. Starší jednání (`parcely-starsi.json`) se neměnila.

29. listopadu 2026 (zvýraznění úvodu usnesení u dalších sloves). Pravidlo pro úvod věty (`J_RES_VERB` v `assets/helpers.js`) rozpoznává i „svěřuje“, „předkládá“, „uděluje“, „povoluje“, „stanoví“, „mění“, „projednala“ a další tvary a překlepy z podkladů. Nově je zvýrazněných 64 usnesení, dřívější úvody se nezměnily; 13 textů, které orgánem a slovesem nezačínají, zůstává bez zvýraznění. Popis v `jednani/README.md` a „Stav sekcí“.

29. listopadu 2026 (přichycený nadpis na Usnesení). Řádek „Poslední usnesení“ se šipkami se při posunu stránky lepí pod lištu hledání a drží, dokud pokračuje výpis (`content/usneseni.html`, popis v `usneseni/README.md` a „Stav sekcí“).

29. listopadu 2026 (nadpis „Poslední usnesení“ a silnější štítek). Na stránce Usnesení je nad výpisem nadpis „Poslední usnesení“ a na konci jeho řádku jedna dvojice šipek místo šipek v každém bloku jednání (`content/usneseni.html`). Rámeček štítku výsledku v Jednání i na Usnesení má 4 px místo 2 px a štítek u termínu se už neláme na dva řádky (`assets/styles.css`). Popis v `usneseni/README.md` a „Stav sekcí“.

29. listopadu 2026 (vzhled štítku výsledku hlasování). Štítek pod hlasy v Jednání i na Usnesení má bílé pozadí, tučný barevný text 16 px a jeden 2px rámeček v barvě textu místo barevné plochy s dvojitým rámečkem; náklon zůstal. Upraveno `assets/styles.css`, popis v `CLAUDE.md`, `usneseni/README.md`, `jednani/README.md` a „Stav sekcí“.

29. listopadu 2026 (Jednání: stejný detail usnesení jako na Usnesení, na žádost uživatele). Společný vzhled je nově jen v `assets/helpers.js` a `assets/styles.css`, z `content/usneseni.html` se tam přesunul. `content/jednani.html`: usnesení má úvod věty na žlutém pozadí, bloky Zodpovídá (s fotkou nebo iniciálami) a Termín s datem ukončení (z `usneseni/terminy.json`), štítek výsledku pod hlasy jako razítko; nad textem bodu je „Předkládá:“ s fotkou nebo iniciálami, rozbalit jde i bod, který má jen předkladatele. Na telefonu je detail usnesení bez odsazení. Pravidlo o společném vzhledu zapsáno do `CLAUDE.md`; `jednani/README.md`, `usneseni/README.md` a „Stav sekcí“ upraveny.

29. listopadu 2026 (Usnesení: štítek výsledku pod hlasy, na žádost uživatele). Štítek „Schváleno“, „Doporučeno“ apod. stojí až za řádky Pro / Proti / Zdrželi se, má větší okraje, je nakloněný o 4° proti směru hodinových ručiček a má dva 2px rámečky (bílý a v barvě pozadí štítku). `assets/helpers.js` (volba `chipDole` u `jVotesBlockHtml()`), `content/usneseni.html`; stránka Jednání se nemění. `usneseni/README.md` a „Stav sekcí“ v `README.md` upraveny.

29. listopadu 2026 (Usnesení: bez mezinadpisu nad kartami, na žádost uživatele). `content/usneseni.html`: odstraněný řádek „Důležitá usnesení (zobrazit vše)“ i jeho podoba „Všechna usnesení (jen důležitá)“ včetně přepínače; filtr zůstává jen ve volbě nahoře. `usneseni/README.md` upraven.

29. listopadu 2026 (Usnesení: Zodpovídá a Termín ve dvou blocích, na žádost uživatele). `content/usneseni.html`: dva bloky po polovině šířky; „Zodpovídá:“ vypadá jako „Předkládá:“ (avatar před textem), „Ukončeno:“ je na jednom řádku pod datem termínu; před délkou projednávání stojí „Jednalo se:“. `usneseni/README.md` a „Stav sekcí“ v `README.md` upraveny.

29. listopadu 2026 (Usnesení: Zodpovídá, Termín a Ukončeno ve třech blocích, na žádost uživatele). `content/usneseni.html`: místo řádku textu tři sloupce po třetině šířky s popiskem nad hodnotou, jméno a datumy tučně, u jména fotka nebo iniciály, vodorovné linky nad bloky i pod nimi. `usneseni/README.md` a „Stav sekcí“ v `README.md` upraveny.

29. listopadu 2026 (Usnesení: úvod věty v odstavci, na žádost uživatele). `content/usneseni.html`: „Rada města schvaluje“ a podobné úvody už nejsou samostatný nadpis, ale začátek odstavce usnesení, tučně na žlutém pozadí; vrátila se i čárka za úvodem, kterou nadpis vypouštěl. Stránka Jednání a obrázek pro sociální sítě se nemění. `usneseni/README.md` a „Stav sekcí“ v `README.md` upraveny.

29. listopadu 2026 (Usnesení: předkladatel vždy pod nadpisem, na žádost uživatele). `content/usneseni.html`: „Předkládá:“ s fotkou nebo iniciálami stojí v kartě pod nadpisem i bez otevření „Celého textu“, v němž se už neopakuje; ukazuje se i u bodů bez důvodové zprávy. `usneseni/README.md` a „Stav sekcí“ v `README.md` upraveny.

29. listopadu 2026 (Usnesení: detail rovnou v kartách, na žádost uživatele). `content/usneseni.html`: okno s detailem usnesení je zrušené, každá karta v pruhu má vypsaný celý detail a je dvakrát širší. Aktivní karta se zapisuje do adresy, otevřený celý text bodu jako `cely-text`. Před textem stojí předkládající s avatarem nebo iniciálami, přepínač „Celý text“ s časem projednávání je pod rozbalovacím boxem, box se rozbaluje plynule a nemá levý rámeček. Odkaz na jiné usnesení posune výpis na jeho kartu. Popis upraven v `usneseni/README.md`.

29. listopadu 2026 (Jednání: oprava výpisu hlasování). `content/jednani.html`: u jednání komisí, výborů a školské rady se v detailu jednání i ve výsledcích hledání vypisovalo „null“ místo počtu, který zápis neuvádí (např. „pro 8 · proti 0 · zdržel se null“). Chybějící počet se teď nevypíše a nula se nedopočítává; neuvádí-li zápis žádný počet, zůstává text „hlasování zápis neuvádí“. Týkalo se záznamů v `skolska-rada.json` a `komise.json`; `vybory.json` má u každého usnesení buď všechny tři počty, nebo žádný. Data se neměnila. `jednani/index.html` přegenerován buildem.

29. listopadu 2026 (Kalendář: nová akce z plakátu). `kalendar/akce.json`: přidána akce „Rozsvícení vánočního stromku“ (29. 11. 2026, 17:00, pořadatel Kulturní středisko) podle plakátu Adventního setkání v Pečeckých novinách 11/2026, str. 12 (stejný plakát, z něhož je záznam „Adventní setkání 2026“ od 14:00). Plakát uvádí „rozsvícení vánočního stromu“ bez místa, proto je `place` prázdné; název podle zadání uživatele, rozdíl popsán v `note`. Generátor `update-kalendar.py` přegeneroval `udalosti.json`, `kalendar.ics`, `posledni-pridane.json`; `build.py` prošel. Google kalendář čeká na synchronizaci (chybí klíč v cloudovém checkoutu). README → „Stav sekcí“: řádek Kalendář přepsán.

29. listopadu 2026 (Nové akce ze sociálních sítí — úplný běh s mezerami; jednou přerušen uživatelem a dokončen). Přečteny Události všech facebookových stránek a skupin v seznamu (jediná nadcházející je Okřídlená svatba 1. 12., už zapsaná), příspěvky a fotky 8 účtů s denní kontrolou (u příspěvků jen nejnovější viditelné), fotky 8 účtů s třídenní lhůtou (vizuálně) a příspěvky Spolku rodičů ZŠ, Volejbalu Pečky a Pečeckého okrašlovacího spolku. Instagram, YouTube a ostatní zdroje s týdenní lhůtou byly ve lhůtě a nečetly se. Nová akce žádná. Plakát Spolku rodičů ZŠ z 25. 11. (adventní dílničky 29. 11., 14–17 h v ZŠ) patří k akci Adventní setkání 2026 a přibyl k ní jako další doklad; 26. 11. nebyl zachycen kvůli chybné značce první fotky. Změny provozu ani zrušené budoucí akce nenalezeny. Aktuality města (2 strany) a kalendář města (`pecky.cz/default/events`, 5 položek od 29. 11.): beze změny. Sportovní hala: 23. 11. – 31. 12. beze změny (116 rezervací); rezervace od 1. 1. 2027 jsou za rozsahem souboru a nezapisovaly se. Mezery: U Marka, Wok, Hasiči a školní jídelna vrátili u Událostí prázdný výstup. `kalendar/akce.json`: 1 doplněný doklad, Google Kalendář bez změn k synchronizaci. `kalendar/nove-akce-stav.json`: posunuta data kontrol, opraveny značky fotek účtů s třídenní lhůtou a popsán správný způsob jejich určení. `kalendar/sportovni-hala.json`: jen datum stažení.

29. listopadu 2026 (Kalendář: zápis do 1. tříd). Na pokyn uživatele doplněny dvě akce, zápis do 1. tříd ZŠ Pečky 27. 1. (12:30–17:00) a 28. 1. 2027 (12:30–15:00), podle plakátu na úřední desce vyvěšeného 24. 11. (`kalendar/akce.json`, `kalendar/udalosti.json`, `kalendar/kalendar.ics`, Google Kalendář synchronizován). Kalendář města `pecky.cz/default/events`: od 29. 11. je v něm 5 položek, všechny už zapsané.

29. listopadu 2026 (Na oběd, ranní běh, neděle). Nové menu nemá žádná restaurace: nejnovější lístek U Marka je z 28. 11., Siňority z 25. 11. a U Stříkačky z 24. 11.; nejnovější viditelný příspěvek u žádné z nich neobsahuje oznámení na dnešek. Školní jídelna: archiv už má 30. 11. (přeskočeno). `naobed/menu.json`: jen datum kontroly. `README.md`: datum kontroly řádku Na oběd.

28. listopadu 2026 (týdenní kontrola zdrojů, večerní běh). Jednání: na usneseni.cz nepřibylo jednání ani zápis (ZM 9/2026 a RM 43/2026 mají jen Pozvánku); u 29 otevřených usnesení se termíny ani ukončení nezměnily (`usneseni/terminy-stazene.json` jen nové datum stažení); záznam ZM 9/2026 na YouTube chybí a odkaz na živé vysílání hlásí soukromé video. Finanční a kontrolní výbor a komise: bez nového zápisu. Školská rada: nový zápis z 10. 11. 2026 (`jednani/skolska-rada.json`, `jednani/shrnuti/2026-11-10-skolska-rada.md`, počty v `jednani/README.md`, událost v `kalendar/udalosti.json` a `.ics`, Google Kalendář synchronizován). Úřední deska: 3 nové dokumenty z 24. a 26. 11. (`o-webu/uredni-deska-monitoring/2026.txt`, přílohy, README s počty, `content/udmonitoring.html`). Sociální sítě: nové počty a data v `content/owebu.html`, zhlédnutí v `content/youtube.html` (10 103). `scripts/build.py`: lastmod stránek YouTube a Úřední deska. Beze změny: Pečecké noviny (poslední číslo 11/2026), Zakázky (193 výsledků), Smlouvy (skupina 189, úřad 51), Monitoring Facebooku (žádný chybějící uzavřený měsíc), Aktuality města, Aktuality Pečeckých služeb, Tělocvična, Prostory, absence.

28. listopadu 2026 (Jednání: nové záhlaví karet). Rozbalené jednání už nevypisuje „Nejdůležitější témata“ a build negeneruje `jednani/shrnuti.json`. Sbalená karta vypadá jako karta na Domů: název s číslem, stáří · datum, upozornění na chybějící zápis, tlačítko videa, avatary od tabletu vpravo na stejném řádku, bez místa konání; u rady a zastupitelstva bez zápisu avatary podle funkcí k datu jednání. Upraveno `content/jednani.html`, `assets/styles.css`, `scripts/build.py`, `jednani/README.md`, `jednani/INSTRUKCE-shrnuti-schuzky.md`, `CLAUDE.md`.

28. listopadu 2026 (Nové akce ze sociálních sítí — úplný běh s mezerami; jednou přerušen uživatelem a dokončen). Přečteny zdroje po lhůtě podle `kalendar/nove-akce-stav.json`: Události facebookových účtů, příspěvky a fotky 8 účtů s denní kontrolou a příspěvky 6 účtů s třídenní lhůtou (u části jen nejnovější viditelné příspěvky). Instagram byl ve lhůtě a nečetl se. Nová akce: pietní vzpomínka na Štěpána Hovorku (2. 12., 16:00, hřbitov v Pečkách), z plakátu Města Pečky na Facebooku; v kalendáři města na pecky.cz není. Mimo Pečky vynechány koncert v Nymburce (11. 12.) a akce Sokola Mochov. Změny provozu ani zrušené budoucí akce nenalezeny. Aktuality města (3 strany) a kalendář města (`pecky.cz/default/events`, 6 položek od 28. 11.): beze změny. Sportovní hala: 23. 11. – 31. 12. beze změny (116 rezervací); rezervace z týdne od 4. 1. 2027 jsou za rozsahem souboru a nezapisovaly se. YouTube Města Pečky: na kartě Živě žádné plánované vysílání. Mezery: obsah Událostí se nevykreslil u Pečeckých služeb, Siňority a ZŠ Pečky, U Marka a Wok jsou dlouhodobě bez výstupu; prázdný výstup bez nalezené akce vrátily i Události Hasičů, školní jídelny, Samer Kebabu, Vinotéky, Western Saloonu a Zabijačkových specialit. `kalendar/akce.json`: přidána 1 akce, Google Kalendář synchronizován. `kalendar/nove-akce-stav.json`: posunuta data kontrol, nová značka fotek Města Pečky, doplněn účet YouTube. `kalendar/sportovni-hala.json`: jen datum stažení.

28. listopadu 2026 (Domů, karta YouTube na konci pásu). Karta „Jednání zastupitelstva na YouTube“ vede přímo na video z posledního proběhlého zastupitelstva (teď ZM 9/2026) místo na přehled zhlédnutí; popis uvádí číslo a datum jednání (`scripts/build.py`, `domu/README.md`).

28. listopadu 2026 (Domů, konec pásu jednání). Šedou kartu nahradily menší karty pod sebou, každá je klikací celá: „Všechna jednání“, „Přijatá usnesení“ a nově „Docházka zastupitelů“ a „Jednání zastupitelstva na YouTube“, všechny s popisem (`scripts/build.py`, `assets/styles.css`, `domu/README.md`).

28. listopadu 2026 (Domů, výška šedé karty v pásu jednání). Karta „Všechna jednání“ už se nenatahuje na výšku nejvyšší karty, výšku má podle obsahu (`assets/styles.css`, `domu/README.md`).

28. listopadu 2026 (Domů, šedá karta v pásu jednání). Text v kartě je zarovnaný vlevo a bloky „Všechna jednání“ a „Přijatá usnesení“ odděluje vodorovná čára (`assets/styles.css`, `domu/README.md`).

28. listopadu 2026 (Domů: popis u Přijatých usnesení). Popis pod odkazem „Přijatá usnesení“ v pásu jednání zní „Pouze přijatá rozhodnutí radních a zastupitelů“. Změny: `scripts/build.py`, `domu/README.md`.

28. listopadu 2026 (Domů: popis archivu v pásu jednání). Za počet zápisů pod odkazem „Všechna jednání“ přibyla věta „Kompletní dokumenty tak, jak je zveřejňuje město.“ Změny: `scripts/build.py`, `domu/README.md`.

28. listopadu 2026 (Domů: šedá karta na konci pásu jednání). Pod odkazem „Všechna jednání“ je počet zápisů v archivu a rok nejstaršího z nich, obojí se počítá z dat. Přibyl druhý odkaz „Přijatá usnesení“ s popisem „Rozhodnutí, která přijali radní a zastupitelé“. Změny: `scripts/build.py`, `assets/styles.css`, `domu/README.md`.

28. listopadu 2026 (Domů: bez ikony PečkyBota). Z karet jednání zmizela ikona PečkyBota. S ní se přestalo vytvářet i okno „PečkyBot píše článek“, protože ho nic jiného neotevíralo; blok „Shrnutí“ se teď na stránkách webu neukazuje, PečkyBot ho dostává dál. Změny: `scripts/build.py`, `domu/README.md`, `CLAUDE.md`, `jednani/README.md`, `jednani/INSTRUKCE-shrnuti-schuzky.md`.

28. listopadu 2026 (Domů: okno PečkyBota). Z okna „PečkyBot píše článek“ zmizel podtitulek „a chce být lepší než Pečecké noviny“. Změny: `scripts/build.py`, `assets/styles.css`, `domu/README.md`.

28. listopadu 2026 (Domů: limity data v kartách jednání). Stáří slovně („před 12 dny“) se v kartě ukazuje nejvýš 14 dní zpětně (dřív 21) a název dne v týdnu nejvýš 7 dní zpětně. Starší karty mají jen datum. Když stránka mezi buildy zestárne, oba údaje skryje `assets/common.js`. Změny: `scripts/build.py`, `assets/common.js`, `domu/README.md`.

28. listopadu 2026 (Domů: bez aktivní karty). V pásu jednání se už žádná karta neoznačuje jako aktivní a zmizel její silný rámeček. Šipky v záhlaví i klávesy se šipkami jen posouvají pás o kartu. Změny: `content/domu.html`, `assets/styles.css`, `domu/README.md`.

28. listopadu 2026 (Domů: výška karet jednání). Karty jednání v pásu mají výšku podle obsahu a jsou zarovnané nahoře. Šedá karta „Všechna jednání“ dál sahá do výšky nejvyšší karty. Změny: `assets/styles.css`, `domu/README.md`.

28. listopadu 2026 (Domů: řádkování v kartách jednání). Body v kartách jednání mají těsnější řádkování (1,3 místo 1,5) a menší mezery mezi sebou (8 px místo 12 px). Popis má stejně velké písmo jako název bodu, jen není tučný. Změny: `assets/styles.css`, `scripts/build.py`.

28. listopadu 2026 (Domů: popis na řádku s názvem). V kartách jednání stojí popis bodu hned za tučným názvem na stejném řádku, oddělený dvojtečkou. Texty shrnutí se nemění. Změny: `scripts/build.py`, `assets/styles.css`, `domu/README.md`, `jednani/INSTRUKCE-shrnuti-schuzky.md`.

28. listopadu 2026 (Domů: podnadpis bloku výborů). Blok „Výbory a komise“ má nad seznamem podnadpis „Kdy naposledy jednali“. Změny: `scripts/build.py`, `domu/README.md`.

28. listopadu 2026 (Domů: nadpis bloku výborů). Blok na konci stránky má nadpis „Výbory a komise“ místo „Poslední jednání výborů“. Stejně znějící podnadpis nad seznamem zmizel, aby se text neopakoval. Změny: `scripts/build.py`, `domu/README.md`.

28. listopadu 2026 (Domů: pořadí na mobilu). Na obrazovkách do 720 px jsou bloky v pořadí Dnes, Poslední jednání, Pečecké noviny a Nově na webu. Na širších obrazovkách se nic nemění. Změny: `scripts/build.py`, `assets/styles.css`, `domu/README.md`.

28. listopadu 2026 (Domů: nadpis pásu jednání). Nadpis pásu s kartami rady a zastupitelstva se změnil z „Jednání rady a zastupitelstva“ na „Poslední jednání“. Dál vede do sekce Jednání. Změny: `scripts/build.py`, `domu/README.md`, `jednani/INSTRUKCE-shrnuti-schuzky.md`.

28. listopadu 2026 (Domů: zlom horních sloupců). Horní dva sloupce se skládají pod sebe až do 720 px, dřív už od 980 px. Chovají se tak stejně jako dvojice bloků na konci stránky. Změny: `assets/styles.css`, `domu/README.md`.

28. listopadu 2026 (Domů: výška horních bloků). Horní bloky už nikdo nenatahuje: Dnes, Pečecké noviny i Nově na webu mají výšku podle obsahu. Natahování dělaly styly, ne skript. Změny: `assets/styles.css`, `domu/README.md`.

28. listopadu 2026 (Domů: odkaz Redakce). V bloku Pečecké noviny je odkaz „Redakce“ za počtem vydaných čísel, ne vedle tlačítka „Prohledat archiv“. Změny: `scripts/build.py`.

28. listopadu 2026 (Domů: Nově na webu). Blok „Nově na webu“ se přesunul z levého sloupce pod Pečecké noviny, na mobilu je taky pod nimi. Oba horní sloupce končí ve stejné výšce. Změny: `scripts/build.py`, `assets/styles.css`, `domu/README.md`.

28. listopadu 2026 (Domů: místo ikony PečkyBota). Ikona PečkyBota je poslední mezi přítomnými, před čárkou s nepřítomnými. Vlastní čárka před ní zmizela. Změny: `scripts/build.py`, `domu/README.md`.

28. listopadu 2026 (Domů: bez budoucích jednání). Pás jednání na Domů neukazuje budoucí jednání, takže z něj vypadla Rada města 43/2026 (30. 11. 2026). Rada se v pásu objeví od dne konání, zastupitelstvo den po něm, vždy až po novém buildu. Změny: `scripts/build.py`, `domu/README.md`, `jednani/INSTRUKCE-shrnuti-schuzky.md`.

28. listopadu 2026 (Domů: upozornění a video v kartách jednání). Upozornění u jednání bez zápisu teď zní „Zápis zatím není k dispozici“, bez zmínky o docházce. „Video“ už není tlačítko pod body, ale malý chip za tímto upozorněním. U jednání se zápisem stojí na stejném místě samotný. Změny: `scripts/build.py`, `assets/styles.css`, `domu/README.md`, `jednani/INSTRUKCE-shrnuti-schuzky.md`.

28. listopadu 2026 (Na oběd: kontrola). U Marka má nové menu na 28. 11. Na lístku chybí číslo dne, datum je z popisku příspěvku. Školní jídelna má nové dny od 30. 11. do 4. 12. Siňorita (poslední lístek na 25. 11.) a U Stříkačky (24. 11.) nové menu nemají. Změny: `naobed/data/u-marka-pecky/2026-11.json`, archiv jídelny v `naobed/data/skolni-jidelna-pecky/`, `naobed/menu.json`, `README.md`.

28. listopadu 2026 (Domů: popisy bodů na mobilu). Karty jednání ukazují popisy bodů zase i na mobilu. Všechny šířky obrazovky teď mají stejný výpis: odrážka, název a popis. Změny: `assets/styles.css`, `domu/README.md`.

28. listopadu 2026 (Domů: odrážky v kartách jednání). Body v kartách mají odrážky na všech šířkách obrazovky, nejen na mobilu. Popisy se dál skrývají jen do 600 px. Změny: `assets/styles.css`, `domu/README.md`.

28. listopadu 2026 (Domů: karty jednání na mobilu). Na obrazovkách do 600 px ukazují karty jen názvy bodů s odrážkami, bez popisů. Na širších obrazovkách se nic nemění. Změny: `assets/styles.css`, `domu/README.md`.

28. listopadu 2026 (Domů: oddělení ikony PečkyBota). Ikonu PečkyBota na konci řady avatarů odděluje stejná svislá čárka jako nepřítomné. Změny: `scripts/build.py`, `domu/README.md`.

28. listopadu 2026 (Domů: klik na kartu jednání). Hlavní tlačítko všech karet je „Detail jednání“ a klik na plochu karty vede na stejné místo. Tlačítko „Přijatá usnesení“ z karet zmizelo. Klik už kartu neoznačuje jako aktivní, aktivní karta se přesouvá jen šipkami. Ikona PečkyBota je proto vidět na všech kartách se zápisem, ne jen na aktivní. Změny: `scripts/build.py`, `content/domu.html`, `assets/styles.css`, `domu/README.md`.

28. listopadu 2026 (Domů: místo budoucího jednání). Věta „Jednání se koná v obřadní síni a je neveřejné“ už není žlutě zvýrazněná nad avatary. Je obyčejným textem za body jednání, oddělená čarou. Žluté upozornění na chybějící zápis zůstává nad avatary. Změny: `scripts/build.py`, `assets/styles.css`, `domu/README.md`.

28. listopadu 2026 (Domů: video v kartách jednání). Odkaz na video už není chip v záhlaví karty, ale obrysové tlačítko „Video“ pod vybranými body. Pravidlo, kdy se ukazuje, se nemění. Změny: `scripts/build.py`, `assets/styles.css`, `domu/README.md`.

28. listopadu 2026 (Domů: úprava data v kartách jednání). Stáří a datum v záhlaví karty mají menší písmo. Stáří je vždy tučné a u budoucího (i dnešního) jednání má žluté pozadí. Před datem je den v týdnu („pondělí 30. listopadu 2026“). Změny: `scripts/build.py`, `assets/styles.css`, `domu/README.md`.

28. listopadu 2026 (Domů: datum v kartách jednání). Stáří („pozítří“, „před 5 dny“) a datum v záhlaví karty už nejsou chipy, ale obyčejný text oddělený tečkou. Zrušilo se i žluté zvýraznění stáří; že chybí zápis, dál říká žluté upozornění nad avatary. „Video“ a „Ustavující zasedání“ zůstávají chipy. Změny: `scripts/build.py`, `assets/styles.css`, `domu/README.md`.

28. listopadu 2026 (Domů: body v kartách jednání). Body jednání v kartách už nejsou seznam s odrážkami, ale obyčejné odstavce: tučný název, pod ním popis, mezi body mezera. Změny: `scripts/build.py`, `assets/styles.css`, `domu/README.md`.

28. listopadu 2026 (Domů: titulek karty zastupitelstva). Karta zastupitelstva v pásu jednání má titulek bez slova „města“, například „Zastupitelstvo 9/2026“. Karta rady zůstává „Rada města N/RRRR“. Změny: `scripts/build.py`, `domu/README.md`.

28. listopadu 2026 (Domů: překryv avatarů). Avatary v kartách jednání se teď překrývají o 14 px místo 2 px, takže zaberou méně místa. Avatar pod ukazatelem nebo se zaměřením vystoupí nad sousedy. Platí jen pro karty v pásu jednání. Změny: `assets/styles.css`, `domu/README.md`.

28. listopadu 2026 (Jednání: dvě zvýraznění na jednání). Každé jednání rady a zastupitelstva s alespoň dvěma body má nejméně dvě zvýraznění, přednostně částky. Do části popisů přibyly částky z usnesení (u rady 42/2026 součet příspěvků 44,7 mil. Kč). Kde vhodná částka k bodu nebyla, je zvýrazněný jiný číselný údaj nebo klíčová fráze. Celkem 605 zvýraznění. Změny: `jednani/shrnuti/*.md`, `jednani/INSTRUKCE-shrnuti-schuzky.md`.

28. listopadu 2026 (Jednání: zvýraznění v bodech shrnutí). Build už sám nezvýrazňuje všechny částky a procenta. V „Nejdůležitějších tématech“ je ručně označená jen jedna krátká fráze na bod, a to u údajů od 500 000 Kč (kromě spolkových dotací), u změn pro obyvatele a u několika hlasování; celkem 50 bodů. Změny: `jednani/shrnuti/*.md`, `scripts/build.py` (`_zvyrazni`, `_zm_temata_li`), `jednani/INSTRUKCE-shrnuti-schuzky.md`.

28. listopadu 2026 (Jednání: titulky ve tvaru výsledku). Na tvar s výsledkem (Schváleno, Doporučeno, Zveřejněn záměr…) převedeny i zbývající starší titulky; asi 40 bodů bez usnesení a bez konkrétní informace vypadlo. Výsledkem začíná 1435 z 1509 bodů, ostatní popisují věci bez usnesení nebo jen z pozvánky. Změny: `jednani/shrnuti/*.md`.

28. listopadu 2026 (Jednání: konkrétní titulky s výsledkem). V „Nejdůležitějších tématech“ shrnutí rady a zastupitelstva jsou obecné titulky („rada řešila“, „rada rozhodla“, „na programu“) nahrazené konkrétními; kde je k bodu usnesení, titulek uvádí výsledek podle jeho znění (Schváleno, Doporučeno, Zamítnuto, Zvolen…). Body bez konkrétního údaje vypadly. Přepsaných je 10 nejnovějších jednání celých a v dalších asi 200 jednáních obecné titulky; ostatní titulky zůstaly. Změny: `jednani/shrnuti/*.md`, `jednani/INSTRUKCE-shrnuti-schuzky.md`.

28. listopadu 2026 (Jednání: 5–6 bodů se samostatnými titulky). Bloky „Nejdůležitější témata“ všech 302 shrnutí rady a zastupitelstva jsou přepsané znovu: 5 až 6 bodů (méně tam, kde jednání víc věcných bodů nemá), titulek do 40 znaků srozumitelný i bez popisu, popis do 70 znaků. Nahrazuje to verzi se 3–4 body z téhož dne. U části starších jednání shrnutí uvádí jen název věci, titulek proto říká jen to, že se jí rada zabývala. Bloky „Shrnutí“ se nezměnily. Změny: `jednani/shrnuti/*.md`, `jednani/INSTRUKCE-shrnuti-schuzky.md`.

28. listopadu 2026 (Jednání: kratší body shrnutí). Bloky „Nejdůležitější témata“ ve shrnutích rady a zastupitelstva mají nově nejvýš 4 body, název do 40 a popis do 70 znaků, bez čísel pozemků a bez označení sekcí webu. Tam, kde jednání mělo víc věcných bodů, přibyl třetí. Bloky „Shrnutí“ se nezměnily. Změny: `jednani/shrnuti/*.md`, `jednani/INSTRUKCE-shrnuti-schuzky.md`; v `CLAUDE.md` a `jednani/README.md` opraveno, kde se blok Shrnutí na webu zobrazuje.

28. listopadu 2026 (Domů: ikona PečkyBota). Textový odkaz „PečkyBot“ pod body jednání nahradila kulatá ikona na konci řady avatarů, až za nepřítomnými. Dál se ukazuje jen na aktivní kartě se zápisem. Okno s článkem má vlevo od nadpisu a perexu větší ikonu PečkyBota. Změny: `scripts/build.py`, `assets/styles.css`, `img/peckybot/ikona-192.png`, `domu/README.md`.

27. listopadu 2026 (Domů: pořadí chipů). Chip „Ustavující zasedání“ je v záhlaví karty jednání poslední, až za chipem „Video“. Změny: `scripts/build.py`, `domu/README.md`.

27. listopadu 2026 (Domů: chipy v kartách jednání). V záhlaví karet rady a zastupitelstva je teď první chip se stářím slovně („za 3 dny“, „předevčírem“) a za ním datum. Měsíc v datu je slovem („30. listopadu 2026“). U jednání starších než 21 dní chip se stářím chybí; když se lhůta překročí bez nového buildu, skryje ho `assets/common.js` podle `data-max-stari`. Změny: `scripts/build.py`, `assets/common.js`, `assets/styles.css`, `domu/README.md`.

27. listopadu 2026 (Domů: výchozí aktivní karta, na žádost uživatele). Po načtení stránky je v pásu jednání aktivní vždy první karta v seznamu, dřív nejnovější jednání se zápisem (`content/domu.html`, `scripts/build.py`). `domu/README.md`: upraven popis.

27. listopadu 2026 (Domů: článek PečkyBota v okně, na žádost uživatele). Odkaz pod body jednání se jmenuje „PečkyBot“ a shrnutí neotevírá v kartě, ale v okně přes celou obrazovku s nadpisem „PečkyBot píše článek“, podtitulkem „a chce být lepší než Pečecké noviny“ a pevným červeným tlačítkem „Zavřít“ (`scripts/build.py`, `assets/styles.css`, `content/domu.html`). Popisy upraveny v `domu/README.md`, `jednani/README.md` a `CLAUDE.md`.

27. listopadu 2026 (Domů: nadpis pásu a obrysové tlačítko, na žádost uživatele). Nadpis „Jednání rady a zastupitelstva“ vede do sekce Jednání. Odkaz „Detail jednání“ má podobu obrysového tlačítka: nová třída `.banner-cta--outline` v `assets/styles.css` (`scripts/build.py`). `domu/README.md`: doplněn popis.

27. listopadu 2026 (Domů: stálé popisy v kartách a nové pořadí bloků, na žádost uživatele). Karty jednání už nemění šířku a popisy bodů mají zobrazené všechny; klik na kartu ji jen označí jako aktivní nebo označení zruší (`content/domu.html`, `assets/styles.css`, `scripts/build.py`). Bloky „Poslední jednání výborů“ a „Spolky z města“ se přesunuly na konec stránky pod karty témat. `domu/README.md` a `jednani/INSTRUKCE-shrnuti-schuzky.md`: upraven popis.

27. listopadu 2026 (Domů: přilepené záhlaví pásu jednání, na žádost uživatele). Nadpis „Jednání rady a zastupitelstva“ se šipkami drží při posouvání stránky pod lištou menu, dokud je pás na obrazovce (`assets/styles.css`, `content/domu.html`). `domu/README.md`: doplněn popis.

27. listopadu 2026 (Domů: okraj aktivní karty a výchozí stav, na žádost uživatele). `assets/styles.css`: rámeček s mezerou nahradil vnější okraj 8 px v barvě karty. `content/domu.html`: po načtení se pás na aktivní kartu neposouvá; šipky mezi kartami přecházejí jen tehdy, když je aktivní karta celá vidět, jinak posouvají pás. `domu/README.md`: upraven popis.

27. listopadu 2026 (Domů: odkaz PečkyBota a rámeček aktivní karty, na žádost uživatele). Odkaz „PečkyBot píše článek“ je pod body jednání a s otevřeným článkem má na konci „(skrýt)“. Aktivní karta má místo žlutého vnitřního rámečku vnější rámeček v barvě karty, oddělený mezerou (`scripts/build.py`, `assets/styles.css`). `domu/README.md`: upraven popis.

27. listopadu 2026 (Domů: výchozí aktivní karta a odkaz PečkyBota, na žádost uživatele). Odkaz „Shrnutí“ se jmenuje „PečkyBot píše článek“ a je jen na aktivní kartě; klik na aktivní kartu ji celou sbalí. Po načtení stránky je aktivní nejnovější jednání se zápisem. Klávesy ← → přepínají karty, jen když je pás v záběru (`scripts/build.py`, `assets/styles.css`, `content/domu.html`). Popisy upraveny v `domu/README.md`, `jednani/README.md` a `CLAUDE.md`.

27. listopadu 2026 (Domů: aktivní karta jednání jako v Usnesení, na žádost uživatele). Rozbalená karta má žlutý rámeček, rozšiřuje se plynule a posune se k okraji textu stránky; klávesami ← → i šipkami v záhlaví pásu se přechází na sousední kartu (`content/domu.html`, `assets/styles.css`). `domu/README.md`: doplněn popis.

27. listopadu 2026 (Domů: rozšíření karet jednání, na žádost uživatele). `assets/styles.css`: rozbalená karta se rozšíří jen na 600 px (dřív 840 px). `content/domu.html`: rozbalená je vždy jen jedna karta, otevření popisů nebo shrnutí sbalí ostatní. `domu/README.md`: upraven popis.

27. listopadu 2026 (Domů: odkaz na detail u karet bez zápisu, na žádost uživatele). `scripts/build.py`: karta jednání bez zápisu má místo hlavního tlačítka textový odkaz „Detail jednání“. `domu/README.md`: doplněn popis.

27. listopadu 2026 (Domů: klik na kartu jednání, na žádost uživatele). Klik na kartu už nevede do Usnesení ani Jednání: ukáže nebo skryje popisy jednotlivých bodů a na širším displeji kartu rozšíří (`scripts/build.py`, `assets/styles.css`, `content/domu.html`). Na usnesení vede tlačítko „Přijatá usnesení“. `domu/README.md` a `jednani/INSTRUKCE-shrnuti-schuzky.md`: upraven popis.

27. listopadu 2026 (Domů: odkaz „Shrnutí“ v kartách, na žádost uživatele). Karty jednání mají opět společnou výšku. Zmizela čára nad shrnutím a odkaz „Shrnutí“ s ikonou PečkyBota stojí mezi tlačítkem „Přijatá usnesení“ a sdílením (`scripts/build.py`, `assets/styles.css`, `content/domu.html`; nový soubor `img/peckybot/ikona-64.png`, zmenšenina `profil_ctverec.png`). Popisy upraveny v `domu/README.md`, `jednani/README.md` a `CLAUDE.md`.

27. listopadu 2026 (Domů: sbalené shrnutí v kartách, na žádost uživatele). Shrnutí v kartách jednání je ve výchozím stavu skryté a otevírá ho textový přepínač „Zobrazit shrnutí“. S otevřeným shrnutím se karta na širším displeji rozšíří až na 840 px a zarovná se s textem stránky (`scripts/build.py`, `assets/styles.css`, `content/domu.html`). `domu/README.md` a `CLAUDE.md`: upraven popis.

27. listopadu 2026 (Domů: výška karet jednání, na žádost uživatele). `assets/styles.css`: karty v pásu jsou vysoké podle svého obsahu a zarovnané nahoru; poslední karta „Všechna jednání“ má výšku aspoň 460 px. `domu/README.md`: upraven popis.

27. listopadu 2026 (Domů: shrnutí jednání v kartách, na žádost uživatele). `scripts/build.py` a `assets/styles.css`: informace o neveřejném jednání budoucí rady je nad avatary se žlutým podkladem; proběhlá jednání se zápisem mají pod body za čarou celý blok Shrnutí ze souboru shrnutí, zmínky usnesení a jednání v něm vedou na příslušné jednání. `CLAUDE.md`, `jednani/README.md`, `jednani/INSTRUKCE-shrnuti-schuzky.md` a `domu/README.md`: upraveno pravidlo, že se blok Shrnutí na webu nezobrazuje.

27. listopadu 2026 (Domů: stručnější karty jednání, na žádost uživatele). `scripts/build.py` a `assets/styles.css`: z karet zmizel odkaz „Všechny body jednání“, nadpis „Jednalo se o:“ a popisy bodů; u bodu zůstal jen název. Budoucí jednání má dál nadpis „Bude se jednat o:“. `domu/README.md` a `jednani/INSTRUKCE-shrnuti-schuzky.md`: upraven popis.

27. listopadu 2026 (Domů: 10 karet jednání a odkazy do Usnesení, na žádost uživatele). `scripts/build.py` a `assets/styles.css`: pás ukazuje 10 jednání; poznámka zní „Zápis a docházka zatím nejsou k dispozici“; pod body je odkaz „Všechny body jednání“; tlačítko se jmenuje „Přijatá usnesení“ a karta se zápisem celá vede na stejné místo v Usnesení. `content/usneseni.html`: nový odkaz na jedno jednání (`#rada-RRRR-MM-DD`, `#zastupitelstvo-RRRR-MM-DD`) posune výpis na jeho blok. Popisy upraveny v `domu/README.md`, `usneseni/README.md` a `jednani/INSTRUKCE-shrnuti-schuzky.md`.

27. listopadu 2026 (Domů: šipky u pásu jednání, na žádost uživatele). V záhlaví pásu nahradily odkaz „Všechna jednání“ šipky, které posouvají vždy o jednu kartu a na krajích jsou neaktivní (`scripts/build.py`, `content/domu.html`, `assets/styles.css`). Odkaz na všechna jednání zůstává v poslední kartě pásu. `domu/README.md`: upraven popis.

27. listopadu 2026 (Domů: vzhled bodů v kartách jednání, na žádost uživatele). `scripts/build.py`: „(Zápis zatím není k dispozici)“ stojí nad avatary, nadpis „Jednalo se o:“ mají i karty se zápisem a každý bod se vypisuje jako tučný název a pod ním popis na samostatném řádku (`_zaznam_bod()`, popis začíná velkým písmenem). `assets/styles.css`: nadpis nad body je bezpatkový a popisy mají menší písmo. `domu/README.md` a `jednani/INSTRUKCE-shrnuti-schuzky.md`: upraven popis.

27. listopadu 2026 (relativní datum slovem na celém webu, na žádost uživatele). Datum o dva dny zpět se píše „předevčírem“ místo „před 2 dny“: `assets/common.js` (`relDatum()`), `scripts/build.py` (`_rel_minule()`) a hláška o chybějícím menu v `content/naobed.html`. `content/jednani.html`: u jednání za dva dny je chip „Pozítří“ místo názvu dne. `content/usneseni.html`: odstraněna vlastní výjimka pro „předevčírem“, kterou už řeší společná funkce. „Zítra“ a „pozítří“ u budoucích dat už ostatní převody používaly.

27. listopadu 2026 (Domů: karty jednání bez zápisu, na žádost uživatele). `scripts/build.py` a `assets/styles.css`: karta rady i zastupitelstva bez zápisu má žlutý chip stáří, nadpis h4 „Bude se jednat o:“ nebo „Jednalo se o:“ se žlutě podloženým „(Zápis zatím není k dispozici)“ a nemá hlavní tlačítko ani textový odkaz „Všechny body z pozvánky...“; kliknutelná je celá karta. `domu/README.md` a `jednani/INSTRUKCE-shrnuti-schuzky.md`: upraven popis.

27. listopadu 2026 (Nové akce ze sociálních sítí — dokončení, úplný běh s mezerami; navazuje na dřívější přerušený průchod téhož dne). Přečteny Události dalších 4 skupin (dohromady 33 ze 44 facebookových účtů, nadcházející jen Okřídlená svatba 1. 12.), příspěvky a fotky 8 účtů s denní kontrolou, příspěvky 26 facebookových účtů s týdenní lhůtou (u části jen nejnovější viditelné příspěvky z jednoho zobrazení stránky), fotky 4 skupin a Pečky Pečákům a Instagram NAŠE PEČKY, Pečky NEXT, AFK Pečky a Pramínek. Nová akce pro Kalendář žádná; mimo Pečky vynechány koncert Romana Hampachera v Nymburce (11. 12.) a zabijačkové hody v Plané (28. 11.). Změny provozu ani zrušené budoucí akce nenalezeny. Aktuality města (3 strany) a kalendář města (`pecky.cz/default/events`, 7 položek od 27. 11.) beze změny. Sportovní hala: 23. 11. – 31. 12. beze změny; rezervace z 1.–3. 1. 2027 jsou za rozsahem souboru a nezapisovaly se. Mezery: záložka Událostí zůstala prázdná u Pečeckých služeb, Siňority, ZŠ Pečky, školní jídelny, U Marka, Wok, Hasičů, Samer Kebabu, Vinotéky, Western Saloonu a Zabijačkových specialit. `kalendar/nove-akce-stav.json`: posunuta data kontrol a značky fotek 8 denních účtů. `kalendar/sportovni-hala.json`: jen datum stažení. `kalendar/akce.json` beze změny.

27. listopadu 2026 (Domů: úprava karty budoucího jednání, na žádost uživatele). `scripts/build.py`: text dole na kartě budoucí rady zní „Jednání se koná v obřadní síni a je neveřejné“ (bez data, místo v 6. pádě ze slovníku `MISTO_V`). `assets/styles.css`: text je menší a chip „za N dní“ v záhlaví karet rady i zastupitelstva je žlutý. Popisy upraveny v `domu/README.md` a `jednani/INSTRUKCE-shrnuti-schuzky.md`.

27. listopadu 2026 (Domů: karta budoucí rady, na žádost uživatele). `scripts/build.py` a `assets/styles.css`: karta rady, která se teprve bude konat, má nad body nadpis „Bude se jednat o“, dole text o termínu, místě a neveřejnosti jednání a místo hlavního tlačítka jen odkaz „Všechny body z pozvánky...“. Ostatní karty beze změny. Popisy doplněny v `domu/README.md` a `jednani/INSTRUKCE-shrnuti-schuzky.md`.

27. listopadu 2026 (kontrola Jednání, na žádost uživatele). Na usneseni.cz přibyla pozvánka na RM 43/2026 (30. 11. 2026, 15:00, obřadní síň, 9 bodů). `jednani/pecky-jednani.json`: nový záznam; `jednani/archive/`: uložena jen s textem pozvánky (seznam pro import sestaven lokálně, Chrome druhé automatické stažení nepustil); `jednani/shrnuti/2026-11-30-rada.md`: shrnutí z programu. `prostory/prostory.json`: u ochozu vodárenské věže `na_programu` (bod 4, dodatek č. 23 s Vantage Towers). Kalendář a Google kalendář: založen termín RM 43/2026. Beze změny: termíny 29 otevřených usnesení, docházka, pozemky, tělocvična (program RM 43 se jí netýká). ZM 9/2026 je bez zápisu, v playlistu „Zasedání ZM“ záznam není a odkaz `youtube.com/live/Q-MbEdYt7lM` hlásí „Video není k dispozici“ (v datech ponechán). Na první stránce úřední desky nebyl žádný dokument k jednáním.

27. listopadu 2026 (Domů: pás jednání přes celé okno, na žádost uživatele). `assets/styles.css` a `content/domu.html`: pás se roztahuje na celou šířku okna a první karta zůstává zarovnaná s textem stránky, stejně jako v Usnesení. `scripts/build.py`: na konec pásu přibyla šedá karta stejného rozměru s odkazem „Všechna jednání“. `domu/README.md`: upraven popis.

27. listopadu 2026 (Domů: úprava karet jednání, na žádost uživatele). `scripts/build.py`: z karet zmizel textový odkaz „Všechna jednání“ (zůstává v záhlaví pásu). Chip „Video“ se řídí stejným pravidlem jako v Usnesení: jen zastupitelstvo s odkazem na záznam nebo živé vysílání. `domu/README.md` a `jednani/INSTRUKCE-shrnuti-schuzky.md`: upraven popis.

27. listopadu 2026 (Domů: nové záhlaví karet jednání, na žádost uživatele). `scripts/build.py`: karty v pásu mají název „Rada města N/RRRR“ / „Zastupitelstvo města N/RRRR“ a pod ním chipy (`_zaznam_chipy()`): datum, stáří jednání, u ustavujícího zasedání štítek s nápovědou a u proběhlého jednání se záznamem odkaz „Video“. Domů nově načítá `assets/helpers.js` kvůli nápovědě. `assets/styles.css`: styly `.zaznam-chipy`, menší nadpis karty. Popisy upraveny v `domu/README.md`, `jednani/README.md`, `jednani/INSTRUKCE-shrnuti-schuzky.md`, `jednani/automation-katastr-parcely.md` a `CLAUDE.md`.

27. listopadu 2026 (Domů: vyrovnání sloupců, na žádost uživatele). `scripts/build.py`: blok „Poslední jednání výborů“ se přesunul z pravého sloupce do levého pod „Nově na webu“. Vlevo jsou Dnes, Nově na webu a jednání výborů, vpravo Pečecké noviny a Spolky z města. Pořadí na mobilu se nemění. `domu/README.md`: doplněno rozložení sloupců.

27. listopadu 2026 (Domů: bannery jednání přesunuty do pásu, na žádost uživatele). `scripts/build.py`: z levého sloupce zmizely bannery „Z rady města“ a „Ze zastupitelstva“; `_dash_shrnuti()` teď vrací jednotlivé karty se stejným obsahem a `_dash_zaznamy()` z nich skládá pás (5 nejnovějších, nahrazuje dopolední stručné karty). Šipky pro starší a novější jednání zrušeny: smazán jejich skript v `assets/common.js`, styly v `assets/styles.css` a soubory `jednani/rada-shrnuti.json` a `jednani/zm-shrnuti.json`. Popisy upraveny v `domu/README.md`, `jednani/README.md`, `jednani/INSTRUKCE-shrnuti-schuzky.md`, `jednani/automation-katastr-parcely.md` a `CLAUDE.md`.

27. listopadu 2026 (Domů: pás posledních jednání, na žádost uživatele). `scripts/build.py`: nová funkce `_dash_zaznamy()` vykreslí nad kartami témat 5 nejnovějších proběhlých jednání rady a zastupitelstva dohromady, seřazených od nejnovějšího (datum, tři témata, počet usnesení nebo stav zápisu, odkaz na detail). `assets/styles.css`: styly `.zaznamy*` a `.zaznam-*` s vodorovným posunem. `domu/README.md`: doplněn řádek v tabulce bloků. Stávající bloky homepage se nemění.

27. listopadu 2026 (Tělocvična: cena po Dodatku č. 2, na žádost uživatele). `content/telocvicna.html`: perex a první číselná karta uvádějí cenu díla 180,1 mil. Kč bez DPH (dřív 211,5 mil. Kč po Dodatku č. 1), do tabulky „Vývoj celkové ceny“ přibyl řádek 7. 10. 2026 (UZ-48-7/26) a opraveno srovnání „dnešní cena“ u Pečeckých novin 9/2014. Úvod je nově bez DPH, protože zápis ZM 7/2026 částku s DPH neuvádí a nedopočítává se.

27. listopadu 2026 (Nové akce ze sociálních sítí — NEÚPLNÉ, přerušeno výpadkem rozšíření Claude in Chrome). Přečteny jen Události u 29 ze 44 facebookových účtů; jediná nadcházející je Okřídlená svatba 1. 12. (Pečecký okrašlovací spolek), v `kalendar/akce.json` už je. Příspěvky ani fotky se nečetly u žádného účtu, Instagram, Aktuality města, kalendář města `pecky.cz/default/events` a sportovní hala také ne. Nenačtené Události: Pečecké služby, Siňorita, ZŠ Pečky, školní jídelna, U Marka, Wok, Hasiči, profily 100057698946750, 100063838821152, 100064156623836, 61568955311869 a skupiny 1080849193521600, 2810954552623451, 302811704063917, 389985379543371. Spojení se neobnovilo ani po opakovaných pokusech s odstupem přes deset minut. `kalendar/nove-akce-stav.json`: datum kontroly Událostí posunuto jen u 29 přečtených účtů, takže další běh začne u zbylých. V `README.md` („Stav sekcí“) u Kalendáře posunuto jen datum kontroly. `kalendar/akce.json` beze změny.

27. listopadu 2026 (odkaz na video k ZM 9/2026, na žádost uživatele). `jednani/pecky-jednani.json`: k ZM 9/2026 (25. 11.) vrácen `links.livestream` (youtube.com/live/Q-MbEdYt7lM), přestože YouTube video hlásí jako soukromé; na playlistu „Zasedání ZM“ ani mezi živými přenosy kanálu města záznam z 25. 11. není. `jednani/automation-kontrola-usneseni-cz.md` (krok 6b): odkaz z pozvánky se kvůli soukromému videu nemaže.

27. listopadu 2026 (Na oběd, nová kontrola na žádost uživatele). Beze změny obsahu. Siňorita (nejnovější lístek 25. 11.) a U Stříkačky (24. 11.) stále bez nového menu a bez novějšího příspěvku s oznámením.

27. listopadu 2026 (Na oběd, opakovaný automatický běh). Beze změny obsahu. U Marka a školní jídelna už měly dnešní menu (přeskočeno). Siňorita (nejnovější lístek 25. 11.) a U Stříkačky (24. 11.) bez nového menu a bez novějšího příspěvku s oznámením; datum kontroly v `naobed/menu.json` i „Stav sekcí“ už bylo 27. 11.

27. listopadu 2026 (běh Na oběd, ruční spuštění dopoledne). U Marka: nové menu na 27. 11. 2026 (`naobed/data/u-marka-pecky/2026-11.json`, `naobed/menu.json`). Školní jídelna už má dnešní jídelníček. Siňorita (nejnovější lístek 25. 11.) a U Stříkačky (24. 11.) bez nového menu a bez oznámení v zobrazených příspěvcích, označeno jako zkontrolováno.

26. listopadu 2026 (Kalendář: rezervace sportovní haly, ruční spuštění). `kalendar/sportovni-hala.json` (předchozí stažení 20. 10.): staženy týdny 19. 10. – 3. 1., záznamy od 19. 10. přepsány (269 → 327 rezervací), 33 rezervací se změnilo z nepotvrzených na potvrzené, u dvou se posunul konec (25. 10. a 22. 11.), florbalový turnaj ČF 12.–13. 12. v systému už není; jména soukromých osob v názvech vynechána. `kalendar/udalosti.json` a `kalendar.ics` přegenerovány bez synchronizace do Google Kalendáře. `kalendar/README.md`: nový stav.

26. listopadu 2026 (Tělocvična: smlouvy a dodatky). `content/telocvicna.html`: nový blok „Smlouvy a dodatky“ před „Otevřenými otázkami“ se sbalenou tabulkou ke kuchyni z let 2015–2016. Zdroje: usnesení v `jednani/pecky-jednani.json`, profil zadavatele na vhodne-uverejneni.cz (zveřejněny texty smlouvy o dílo, dodatků č. 1 a 2, smlouvy na technický dozor s dodatkem č. 1 a smlouvy na oplocení; texty se nestahovaly ani nečetly), Hlídač státu (zakázky). U technického dozoru uvádí usnesení 1 418 000 Kč a Hlídač státu 1 419 000 Kč. Registr smluv na dotazy k tělocvičně nic nevrátil.

26. listopadu 2026 (oprava synchronizace Google Kalendáře). `kalendar/scripts/sync-google.py`: mazání události, která v Google Kalendáři už není (HTTP 404/410), běh neukončí. Kontrola `--dry-run` po chybě z kontroly jednání: 5257 událostí ve zdroji i v kalendáři, žádné rozdíly.

26. listopadu 2026 (kontrola jednání). `jednani/pecky-jednani.json`: RM 42/2026 (23. 11.) doplněna o zápis, 20 bodů (nový bod 20 Elektřina) a 10 usnesení; u ZM 9/2026 (25. 11.) odstraněn `links.livestream`, protože video na YouTube je soukromé a na playlistu „Zasedání ZM“ záznam zatím není; zápis ZM 9 nezveřejněn. `jednani/archive/`: RM 42 přepsána úplným zápisem, přidána pozvánka ZM 9. Termíny: zkontrolováno 39 otevřených usnesení, u 10 doplněno ukončení. `jednani/shrnuti/2026-11-23-rada.md` přepsáno podle zápisu. `content/telocvicna.html` a `telocvicna/HISTORIE.md`: RM 42, bod 3. Pozemky a parcely přegenerovány (p. č. 342/37 z UR-362-42/26 bez odkazu), docházka přepočtena, Prostory zkontrolovány beze změny. Úřední deska: pozvánka na ZM 25. 11. sedí, zápis ZM 9 zatím chybí. Kalendář přegenerován, synchronizace Google Kalendáře selhala (HTTP 410, „Resource has been deleted“).

26. listopadu 2026 (Kalendář: duplicity tanečních kurzů). V `kalendar/akce.json` sloučeno 17 dvojitých termínů tanečních kurzů v kulturním domě (19. 9. – 12. 12. 2026): 9 sobotních odpoledních lekcí a 8 prodloužených hodin a věnečků, zapsaných zvlášť z programu Kulturního střediska a z webu Vzdělávacího centra. Zůstal záznam s plakátem Kulturního střediska, doklad z vzcentrum.cz se přesunul do jeho `evidence`, doplněn čas konce, skupina a věk. Smazány také 4 běžné večerní lekce od 18:30 (10. 10., 31. 10., 21. 11. a 12. 12.), které se překrývaly s prodlouženou hodinou nebo věnečkem večerní skupiny od 18:00; vysvětlení je v `note` zbylého záznamu. Kalendář přegenerován a synchronizován do Google Kalendáře.

26. listopadu 2026 (náhledy pro sdílení). Nové obrázky 1200×630 (og:image) pro Na oběd, Kalendář, Pečecké noviny, Jednání, Usnesení, Lidi, Obchvat, Vodu, Tělocvičnu a Plán (`<sekce>/og-image.png`), nový výchozí `img/og-image.png` a nový náhled PečkyBota `img/peckybot/og-image.png`. `scripts/build.py` použije `<sekce>/og-image.png`, pokud ve složce sekce existuje, jinak výchozí obrázek. Zdroj návrhů: Figma, komponenta „OG / Téma“.

26. listopadu 2026 (Nové akce ze sociálních sítí — úplný běh s mezerami). Přečteny zdroje po lhůtě podle `kalendar/nove-akce-stav.json` a Události Facebook účtů; Instagram byl ve lhůtě a nečetl se. Nová akce: Vánoční výstava žáků výtvarného oboru ZUŠ Pečky (7.–11. 12. 2026) z Aktualit města (3 strany). V `kalendar/akce.json` sloučeny dvě dvojité položky: Vánoční jarmark v MŠ Mašinka (9. 12.) a Tak trochu vánoční keramika (5. 12., dva záznamy se stejným `id`); Google Kalendář synchronizován. Kalendář města (`pecky.cz/default/events`): 7 budoucích položek, všechny už zapsané. Změny provozu ani zrušené budoucí akce nenalezeny. Mezery: Události Pečeckých služeb, Siňority a ZŠ Pečky se nevykreslily, Wok a U Marka dlouhodobě bez výstupu. Dosavadní značka fotek knihovny neodpovídala první dlaždici, v `kalendar/nove-akce-stav.json` je opravená a vada popsaná v poznámce.

26. listopadu 2026 (denní běh Na oběd). U Marka: nové menu na 26. 11. 2026 (`naobed/data/u-marka-pecky/2026-11.json`, `naobed/menu.json`). Školní jídelna už má dnešní jídelníček. Siňorita (nejnovější lístek 25. 11.) a U Stříkačky (24. 11.) bez nového menu a bez oznámení v zobrazených příspěvcích, označeno jako zkontrolováno.

25. listopadu 2026 (Nové akce ze sociálních sítí — NEÚPLNÉ, druhý průchod). Dočteny Události u všech Facebook účtů (žádná nová budoucí akce; Okřídlená svatba 1. 12. už v kalendáři) a příspěvky u Kulturního střediska, knihovny, Naše Pečky, ZŠ Pečky, železničních modelářů, Spolku rodičů, Pramínku a AFK (bez nové akce; sbírka pro Huslík bez termínu). Zbývají fotky všech účtů, Instagram a příspěvky u malých účtů a skupin. Beze změny v akce.json.

25. listopadu 2026 (Nové akce ze sociálních sítí — NEÚPLNÉ). Přečteny Aktuality města (3 strany) a události u 12 účtů (Město Pečky, Kulturní středisko, knihovna, Vzdělávací centrum, Sokol, Naše Pečky, skupina 514789833279969 aj.), příspěvky u Města, Vzdělávacího centra, Sokola, Siňority a Pečeckých služeb. Nová akce: Vánoční jarmark v MŠ Mašinka (9. 12. 2026) z Aktualit města — `kalendar/akce.json`, Google Kalendář synchronizován. Stav průchodu v `kalendar/nove-akce-stav.json` aktualizován jen u přečtených zdrojů; zbylé zdroje (fotky všech účtů, Instagram, většina příspěvků ostatních účtů) zůstávají po lhůtě.

25. listopadu 2026 (denní běh Na oběd). U Marka: nové menu na 25. 11. 2026 (`naobed/data/u-marka-pecky/2026-11.json`, `naobed/menu.json`). Siňorita už měla dnešní menu (přeskočeno), školní jídelna už má dnešní jídelníček, U Stříkačky bez nového menu (nejnovější lístek 24. 11.; profil se nevykreslil, oznámení nelze ověřit).

24. listopadu 2026 (Obchvat: tučné zmínky starostů). Všechny zmínky starosty/starostky (Urban, Švejnohová) v tabulkách časové osy jsou vytučněné — `content/obchvat.html`.

24. listopadu 2026 (Obchvat: odkazy a jména v tabulkách). Všechna konkrétní usnesení (UR-12-1/22, UZ-24-3/21, UR-194-19/21, UZ-31-4/23, UZ-79-6/22, UZ-80-6/22, UR-244-25/26, UZ-39-6/26) jsou odkazy na příslušné jednání; u zmínek starosty/starostky doplněna jména (Milan Urban 2016–2017, Alena Švejnohová u RM 10. 1. 2022) — `content/obchvat.html`.

24. listopadu 2026 (úprava Domů). Nad patičkou přibyly tři karty témat (Obchvat, Voda, Tělocvična) s obrázkem a názvem: `_dash_temata()` ve `scripts/build.py`, styly `.tema-karty` v `assets/styles.css`.

24. listopadu 2026 (Obchvat: zvýraznění čísel v perexu výkupu). V perexu bloku „Výkup pozemků“ v `content/obchvat.html` tučně zvýrazněn celkový počet parcel (107) a počet parcel aspoň zčásti v soukromém vlastnictví (53).

24. listopadu 2026 (Obchvat: přesun bloku o výkupu a úprava grafu). Blok „Výkup pozemků“ v `content/obchvat.html` přesunut hned pod banner „Kde projekt stojí“ (před časovou osu). Z grafu odstraněn pruh s výměrou parcel a legenda; vlastníci jsou popsaní přímo ve výsečích zbylého pruhu podle počtu parcel (na mobilu svislý pruh), nejmenší výseč (2 parcely) má vlastní popisek s čárou. Tabulka s výměrou zůstává v rozbalovacím „Zobrazit jako tabulku“.

24. listopadu 2026 (Obchvat: graf místo tabulky vlastnictví). V bloku „Výkup pozemků“ v `content/obchvat.html` nahrazena tabulka vlastnictví dvěma segmentovými pruhy (podle počtu parcel a podle výměry celých parcel) s legendou, počty a podíly; tabulka zůstala pod grafem v rozbalovacím „Zobrazit jako tabulku“. CSS z tokenů v `<style>` stránky.

24. listopadu 2026 (Obchvat: blok o výkupu pozemků). V `content/obchvat.html` přidán blok „Výkup pozemků“ (za časovou osou): tabulka vlastnictví 106 z 107 parcel pod trasou podle Nahlížení do KN k 24. 11. 2026 (53 parcel aspoň zčásti soukromých, 31 město, 10 kraj, 12 stát a obce; parcela 531 v katastru nenalezena), tabulka doložených kroků výkupu 2008–2025 (z územního rozhodnutí 20. 11. 2025, jednání, novin) a callout s mezerami (kdy a za kolik byly pozemky získány, zda je výkup hlavní překážkou). Seznam parcel z výroku územního rozhodnutí, vlastníci z katastru po CAPTCHA zadané uživatelem; jména soukromých osob se neuvádějí. Přepsán řádek Obchvat ve „Stavu sekcí“.

24. listopadu 2026 (Obchvat: počítadlo „bez novinky“). První řádek časové osy v `content/obchvat.html` je výrazné počítadlo celých měsíců od posledního doloženého kroku (`data-date="2026-03-02"` na `#obchvat-pocitadlo`); počet dopočítává JS při načtení stránky, do souboru se nezapisuje. `obchvat/README.md`: postup přepsání při nové události.

24. listopadu 2026 (Obchvat: řazení tabulky o staré silnici). Řádky tabulky „Stará silnice II/329 a přechod u hřbitova“ v `content/obchvat.html` přeřazeny od nejnovějších po nejstarší, stejně jako časová osa.

24. listopadu 2026 (Obchvat: banner s aktuálním stavem a přeřazení). V `content/obchvat.html` pod situační mapou přidán banner „Kde projekt stojí“ (sdílené `.banner`, čtyřkrokový ukazatel Územní plán / Projektová dokumentace / Územní rozhodnutí / Stavební povolení a stavba – nedohledáno, poslední doložený krok RM 2. 3. 2026, datum kontroly zdrojů, odkaz na časovou osu); původní callout „Aktuální fáze“ pod tabulkou odstraněn. Bloky „Co o obchvatu říká územní plán“ a „Zástavba, která s obchvatem počítá“ přesunuty na konec stránky před zdroje. Časová osa řazena od nejnovějších událostí k nejstarším. `obchvat/README.md` upraven (obsah, postup).

24. listopadu 2026 (Obchvat: doplnění časové osy z posledních jednání). Prohledána jednání do ZM 25. 11. 2026, shrnutí, úřední deska 2026, noviny a Facebook města: k severnímu obchvatu po RM 2. 3. 2026 nic nového, proto časová osa a „Aktuální fáze“ v `content/obchvat.html` beze změny. Do oddílu „Stará silnice II/329 a přechod u hřbitova“ přidány dva řádky: přechod pro chodce na Tř. Jana Švermy u Hellichovy (úřední deska 15. 4., RM 29. 6., ZM 16. 9. 2026, UZ-39-6/26) a oprava II/329 u OC Billa (KSÚS; uzavírka 1.–13. 9. se neuskutečnila, nový termín 2.–15. 11. 2026). Přepsán řádek Obchvat ve „Stavu sekcí“ v `README.md`.

24. listopadu 2026 (Kalendář: plakát Zápis do 1. tříd z Facebooku ZŠ Pečky). Akce Zápis do 1. ročníku (27. 1. 2027 12:30–17:00 a 28. 1. 2027 12:30–15:00) už v `kalendar/akce.json` byla z Organizace školního roku; plakát přidán jako `evidence[0]` a doplněno místo (učebny č. 7 a 9 v přízemí nové budovy), konec zápisu (`time_end`), okruh dětí a rezervace v ZápisyOnline (od 1. 12. 2026 v 8:00 do 26. 1. 2027 ve 12:00). `pecky.cz/default/events` srovnán: 9 položek, beze změny. Google kalendář: 2 události upraveny. Samostatná událost „zahájení rezervací 1. 12. 2026“ nezapsána.

24. listopadu 2026 (O webu: nový zdroj Pamětní kniha obce Pečky z roku 1888). Na zadání uživatele přidán do `sources.json` záznam `soa-praha-pametni-kniha-pecky-1888` (eBadatelna Státního oblastního archivu v Praze, stav „nevytěženo“) a odkaz v O webu → Odkazy (`content/owebu.html`). Název podle zadání, obsah knihy ověřen nebyl (stránka eBadatelny se načítá skriptem). Řádek O webu ve Stavu sekcí přepsán podle pravidla „jen poslední změna“; dřívější text řádku (úřední deska 24. 11. 2026, kontrola sociálních sítí 23. 11. 2026) tím z tabulky zmizel.

24. listopadu 2026 (Na oběd: Siňorita, menu na zítřek podle odkazu uživatele). Z příspěvku na Facebooku Siňority přepsán lístek „Nabídka dne – 25. 11. 2026“ (2 polévky, menu 139 Kč, 4 hlavní jídla, 2 saláty, na 26. 11. Španělský ptáček, rýže) do `naobed/data/sinorita-pecky/2026-11.json` a `naobed/menu.json`. Ostatní restaurace v tomto běhu nekontrolovány. Fotografie se neukládala.

24. listopadu 2026 (Kalendář: Latina pro ženy, nový zdroj). K 7 lekcím kurzu „Latina pro ženy (Lady Latin Dance, Winter Edition)“ v `kalendar/akce.json` přidán příspěvek Adély Svěcené z 21. 11. 2026 ze skupiny Máme rádi Pečky a web trenérky tsld.cz/adell/lady.html (úterý 20:15–21:15, KS Pečky, 7 lekcí, 1 400 Kč) jako `evidence[0]` (odkaz karty teď vede na web). Nový zdroj `web-tsld-adell` v `sources.json` a odkaz v O webu → Odkazy. Web kurz označuje „mírně pokročilé“, příspěvek „i pro začátečnice“ — rozpor zapsán v poznámce. Google kalendář: 7 událostí upraveno (nový odkaz).

24. listopadu 2026 (týdenní kontrola DoPecek-update, ruční spuštění). Jednání (usneseni.cz): beze změny, RM 42/2026 (23. 11.) zatím jen s pozvánkou, ZM 9/2026 má livestream. Výbory a komise: beze změny. Úřední deska: +1 dokument (pozvánka na ZM 9/2026, vyvěšeno 18. 11. 2026, 3 přílohy; program 18 bodů a odkaz na přenos sedí s webem) → `o-webu/uredni-deska-monitoring/2026.txt`, `prilohy-2026.txt`, `content/udmonitoring.html`. Aktuality Pečeckých služeb: oznámení „Děkujeme za vaši všímavost“ (3. 11. 2026, opraveny tři úniky) doplněno jako zdroj k události 27. 10. 2026 → `voda/havarie-odstavky-vody.json`, `voda/README.md` (73 zdrojů); archiv typů Havárie/Odpady/Vodoměry neprocházen. Smlouvy: souhrn skupiny 188 → 189 smluv / 105 677 295 Kč (smlouva z 12. 11. už je v Hlídači; úřední dotaz dnes vrátil přechodně 160, pak 189) → `content/smlouvy.html`. Zakázky: beze změny (193 výsledků, 13 ID ve snímku). Noviny: beze změny (poslední 11/2026). Facebook monitoring: beze změny. Sociální sítě a Aktuality města tento běh nespuštěny (průchody 20.–24. 11. už proběhly).

24. listopadu 2026 (Kalendář: Adventní koncert z příspěvku ve skupině Máme rádi Pečky, denní kontrola skupiny). Plakát z příspěvku z 22. 11. 2026 → nová akce „Adventní koncert – Tetrapunkt“ (6. 12. 2026, 16:00, kubistický kostel, Husovo nám. 480; vstupné dobrovolné; pořadatel na plakátu neuveden) v `kalendar/akce.json`, Google sync proběhl. Důvod, proč ji běh nezachytil: skupina měla v `kalendar/nove-akce-stav.json` týdenní lhůtu (příspěvky naposledy 20. 11.); skupina Máme rádi Pečky se nově kontroluje denně (`tier: "denne"`).

24. listopadu 2026 (Kalendář: akce z odkazu na příspěvek ve skupině Máme rádi Pečky). Příspěvek Lenky Duškové z 24. 11. 2026 s plakátem DartsCup.cz → nová akce „Šipkový turnaj DartsCup.cz“ (25. 11. 2026, 18:30, Hřiště, Ke hřišti 193, Velké Chvalovice) v `kalendar/akce.json`; pořadatel jen `organizer_name` „DartsCup.cz“ (odvozeno z loga, stejně jako u turnaje 16. 9. 2026), kontakty z plakátu v `note`. Přegenerovány `udalosti.json`, `kalendar.ics`, `posledni-pridane.json` a stránky, Google kalendář synchronizován (1 akce založena). `pecky.cz/default/events` srovnán s `akce.json` (9 nadcházejících položek): Digitální odysea (6 lekcí), Adventní setkání v Pečkách (29. 11.), Adventní setkání ve Velkých Chvalovicích (28. 11.) a Divadlo pro dospělé (27. 11.) dostaly zprávu pecky.cz jako `evidence[0]` (u Divadla doplněn název Vzpomínky zůstanou, vstupné a předprodej, u Adventního setkání v Pečkách popsán rozpor začátku 16. 11. v kalendáři města); nově zapsána Virtuální univerzita třetího věku (6 termínů každý druhý čtvrtek 1. 10.–10. 12. 2026, dopočtené, bez hodiny); ostatní 3 položky beze změny. Google kalendář: 6 založeno, 9 upraveno.

24. listopadu 2026 (Nové akce ze sociálních sítí, třetí průchod, bez nových akcí). Přečteny Fotky 7 denních Facebook účtů (Město, KS, knihovna, VZ centrum, Pečecké služby, Sokol, Siňorita): první dlaždice shodná s uloženou značkou (u Města značka nově uložena, nahoře 17. listopad, Den válečných veteránů, výběrová řízení – beze změny). Nové akce a změny provozu nenalezeny (projito 7 denních zdrojů po lhůtě; ostatní zdroje v lhůtě, 51 účtů ve stavovém souboru). Mezery beze změny: Wok, U Marka, Hasiči a Instagram bez záložky Události. `kalendar/nove-akce-stav.json`: Fotky těchto 7 účtů k 24. 11.

24. listopadu 2026 (Nové akce ze sociálních sítí, druhý průchod, stále NEÚPLNÉ). Doplněny příspěvky Siňority, NAŠE PEČKY, ZŠ Pečky a Instagramu (NAŠE PEČKY, Pečky NEXT, AFK, KC Pramínek): žádná nová akce (Vertěp a Překvapení z korálků už v Kalendáři, zápas AFK z 17. 11. proběhl). `kalendar/nove-akce-stav.json`: příspěvky těchto 7 účtů k 24. 11. Po lhůtě zůstávají příspěvky a fotky ostatních účtů (týdenní skupina, Instagram s týdenní lhůtou).

24. listopadu 2026 (Nové akce ze sociálních sítí, automatický běh, NEÚPLNÉ). Přes Chrome přečteny Události všech Facebook účtů a skupin (kromě Woku, U Marka, Hasičů a školní jídelny bez záložky/s prázdným výstupem) a příspěvky 6 denních účtů (Město, Pečecké služby, KS, knihovna, VZ centrum, Sokol); Aktuality města všechny 3 strany. Nová akce: Vánoční Bookstart – klubík Sovičky, 1. 12. 2026 16:30 (příspěvek knihovny z 22. 11., `kalendar/akce.json`, Google sync proběhl). Aktuality města: vše už v Kalendáři, beze změny. Změny provozu: žádné nalezeny. `kalendar/nove-akce-stav.json`: Události k 24. 11., příspěvky 6 denních účtů; příspěvky a fotky ostatních účtů a Instagram nečteny (po lhůtě), mezery: ZŠ Pečky a Pečecké služby/Siňorita bez záložky Události.

24. listopadu 2026 (Na oběd, automatický běh). U Marka, Siňorita a U Stříkačky: nový lístek na 24. 11. 2026 zapsán do naobed/data a menu.json; školní jídelna už má jídelníček (přeskočeno).

23. listopadu 2026 (Na oběd, automatický běh). U Marka a Siňorita: nový lístek na 23. 11. 2026 zapsán do naobed/data a menu.json; U Stříkačky bez nového menu (poslední lístek 20. 11., žádné oznámení), jen označeno jako zkontrolováno; školní jídelna už měla jídelníček na dnešek.

23. listopadu 2026 (Kontrola sociálních sítí, automatický běh). Přečteno všech 56 řádků v O webu přes Chrome (FB po jednom účtu, Instagram 5 dlaždic, YouTube). Změněné počty u 17 účtů (`content/owebu.html`): skupina Pravoslavná obec 395 členů (+4), Pečky srdcem/ZŠ Pečky při ZŠ Kolín 153 (+5), ZŠ Pečky 243 (+3), hospoda na hřišti IG 272 (+2), Pečky NEXT FB 332 (+2), Hasiči JPO II 949 (−2), IG streetpeopleofpecky 1 187 (−2) a další o ±1. Nová aktivita u 21 účtů. Instagram streetpeopleofpecky: nejnovější z prvních 5 dlaždic je 22. 8. 2026 (starší než dosud zapsané 27. 8.), datum proto ponecháno. Mezery: Asia&Wok (FB bez dat o datu), YouTube — datum posledního videa (playlist „Zasedání ZM“ ukazuje „před 2 týdny“, zapsané 4. 11. ponecháno) a skript `jednani/update-youtube.py` skončil na časovém limitu (zhlédnutí ZM nepřečteno, `content/youtube.html` beze změny). Monitoring Facebooku města v tomto běhu nespuštěn (časová náročnost, Chrome se opakovaně odpojoval u delších dávek).

23. listopadu 2026 (Nové akce ze sociálních sítí, pátý průchod téhož dne — NEÚPLNÉ). Příspěvky Facebooku čteny u dalších 8 účtů se 3denní lhůtou (NAŠE PEČKY, ZŠ Pečky, Spolek železničních modelářů, Spolek rodičů, KC Pramínek, AFK, Volejbal, Okrašlovací spolek): žádná nová akce ani změna provozu; nejnovější příspěvky jsou výsledky, volební příspěvky nebo už zapsané adventní setkání. Všechny účty s denní a 3denní lhůtou mají Události, fotky i příspěvky z 23. 11. (výjimky: Siňorita, ZŠ Pečky — Události bez obsahu). Zbývá: příspěvky účtů s týdenní lhůtou (~37, včetně skupin), strana 2 Aktualit města, mezery z Událostí; lhůta týdenních účtů (7 dnů od 20. 11.) ještě neuplynula.

23. listopadu 2026 (Nové akce ze sociálních sítí, čtvrtý průchod téhož dne — NEÚPLNÉ). Příspěvky Facebooku čteny přes texty příspěvků (`story_message`, projeto 6 účtů: Město Pečky, KS Pečky, Knihovna, VZ centrum, Pečecké služby, TJ Sokol). Nová akce ani změna provozu nenalezena: poslední příspěvky KS (turnaj FIFA 1. 11.), Pečeckých služeb (září) a města (koncerty ZUŠ, zpravodaj) jsou buď proběhlé, nebo už v Kalendáři. Siňorita bez načteného obsahu (mezera). Zbývá: příspěvky 45 dalších účtů a skupin, strana 2 Aktualit města, mezery z Událostí.

23. listopadu 2026 (Nové akce ze sociálních sítí, třetí průchod téhož dne — NEÚPLNÉ). Fotky: u všech Facebook stránek a profilů (kromě Pečky Pečákům, kde se dlaždice nenačetly) se první dlaždice na /photos shoduje s `photo_marker`, tedy žádné nové fotky ani plakáty od 20. 11.; datum kontroly fotek obnoveno. Skupiny (5) neměly uloženou značku — uložena aktuální značka první dlaždice `/media`, obsah skupin tento průchod nečten. Instagram: projito všech 8 účtů (posledních 4–6 příspěvků), plakáty z 21. 11. přečteny vizuálně. Nové akce: Vánoční šipkový turnaj (25. 12. 2026, 15:00, Hospoda na Hřišti, Instagram), Vertěp aneb Vánoční příběh trochu jinak (4. 12. 2026, 17:00, KC Pramínek Dobřichov, Instagram); u Tvoření s Jitkou (23. 11.) doplněn čas 17:00 a doklad z Instagramu; Švadlenka už zapsána. Změny provozu nenalezeny. Spuštěn `update-kalendar.py` (2 nové události, 1 úprava) a build. Zbývá: příspěvky Facebooku (vrací jen jeden příspěvek na účet), strana 2 Aktualit města, mezery z Událostí.

23. listopadu 2026 (Nové akce ze sociálních sítí, druhý průchod téhož dne — NEÚPLNÉ). Projity Události dalších 22 účtů (celkem 27 z 51 s načtenými Událostmi): žádná nová budoucí akce; Pouť do Říma (24. 11., 18:30, Okrašlovací spolek) už v Kalendáři byla, doplněn doklad z události na Facebooku (`kalendar/akce.json`). Mezery (prázdný výstup po načtení): Škola Pečky, Siňorita, Wok, U Marka, ZUŠ (100057698946750), 100063838821152, 61568955311869, Western Saloon (FB); Pečecké služby bez záložky. Příspěvky, fotky, Instagram a strana 2 Aktualit města zůstávají nepročtené. Stavový soubor aktualizován. Změny provozu nenalezeny.

23. listopadu 2026 (Nové akce ze sociálních sítí, automatický běh — NEÚPLNÉ). Projito jen 5 z 51 účtů (Události: Město Pečky, KS Pečky, Knihovna, VZ centrum, TJ Sokol — všude jen uplynulé události, žádná budoucí). Pečecké služby nemají záložku Události, Siňorita vrátila prázdný výstup (mezera). Příspěvky a fotky účtů nečteny: Facebook vracel jen jeden příspěvek na účet. Aktuality města: strana 1 porovnána s Kalendářem (betlémy, adventní setkání 28. a 29. 11., koncerty ZUŠ 15. a 18. 12. už zapsány), strana 2 se nepodařilo otevřít. Nové akce nenalezeny (projito 5 z 51), změny provozu nenalezeny. Aktualizován `kalendar/nove-akce-stav.json` (datum Událostí u 5 účtů). Příští běh začne u nejstarších zdrojů.

21. listopadu 2026 (Na oběd, opakovaný automatický běh). U Marka: nový lístek na 21. 11. 2026 přepsán do `naobed/data/u-marka-pecky/2026-11.json` (polévka, 13 jídel, doplňky). Siňorita (19. 11.) a U Stříkačky (20. 11.) bez nového lístku, označeno jako zkontrolované v `naobed/menu.json`. Školní jídelna už má jídelníček na 23.–27. 11., přeskočena. Přegenerována stránka /naobed/ a changelog.

21. listopadu 2026 (kontrola jednání, automatický běh). Usneseni.cz: nové jednání nepřibylo, ZM 9/2026 (25. 11.) a RM 42/2026 (23. 11.) mají jen pozvánku. `jednani/pecky-jednani.json`: RM 41/2026 (16. 11.) doplněna o zápis a 16 usnesení, nová RM 42/2026 s programem z pozvánky (19 bodů); obě jednání uložena do `jednani/archive/` a `index.json`; jmenovité hlasování ZM kompletní. Termíny a ukončení: obnoveno 36 otevřených usnesení (`usneseni/terminy-stazene.json`, `terminy.json`), usnesení RM 41/2026 dostala odpovědné osoby a termíny. Shrnutí: `jednani/shrnuti/2026-11-16-rada.md` přepsáno podle zápisu, nové `2026-11-23-rada.md` (jen program). Tělocvična (`content/telocvicna.html`): nový řádek RM 41/2026, bod 3 (zateplení kuchyně, práce na střeše). Kalendář a Google synchronizace přegenerovány dříve v běhu, `absence.json` a Prostory přepočteny. Úřední deska: pozvánka na ZM 25. 11. 2026 vyvěšena od 18. 11., sedí s usneseni.cz (datum); příloha s odkazem na YouTube není pojmenovaná jako dřív, `links.livestream` ponecháno. YouTube: ZM 9 bez záznamu (neproběhlo), ostatní ZM beze změny, `video_ts` kompletní. Pozemky a Prostory: zkontrolováno, beze změny.

21. listopadu 2026 (denní kontrola obědů, automatický běh). Školní jídelna: do `naobed/data/skolni-jidelna-pecky/2026-11.json` přibyl jídelníček na 23.–27. 11. 2026. U Marka, Siňorita a U Stříkačky: na Facebooku není lístek novější než dosavadní (20. 11., 19. 11., 20. 11.), v `naobed/menu.json` jen aktualizováno `checked`. Build přegeneroval `/naobed/`, Domů a PečkyBota.

20. listopadu 2026 (kontrola sociálních sítí, automatický běh). Přečteno všech 56 účtů přes Chrome (Facebook, Instagram, YouTube). `content/owebu.html`: změněné počty u 24 účtů (+8 skupina Pravoslavná obec 391, +8 skupina NAŠE PEČKY – komunita 554, +13 ZŠ Pečky 240, +4 Instagram AFK 366, +4 U Stříkačky 531, +3 Instagram Nejen kavárna 523, +3 Švejnohová 975, +2 u několika dalších, −5 Instagram streetpeopleofpecky 1 189, −1 Studio Anett a Instagram NAŠE PEČKY), nová aktivita u 28 účtů; ZŠ Pečky přesunuta nad TJ Sokol kvůli pořadí. Instagram streetpeopleofpecky: v prvních 5 dlaždicích je nejnovější 22. 8., dosavadní 27. 8. ponecháno (nepotvrzeno, nahlášeno jako mezera). Pečky NEXT (FB, IG) a U Marka mají shodný čas příspěvku 20. 11. ráno (společná publikace). `content/youtube.html`: zhlédnutí ZM 9 979 (+8), nejvíc ZM 6/2026 (980); `lastmod` youtube ve `scripts/build.py` 2026-11-20. Wok Pečky: datum příspěvku stále nedostupné. YouTube kanál 105 odběratelů, poslední video ZM 8/2026 (4. 11.) beze změny. Monitoring Facebooku města: 2026-11 znovu stažen (13 nových příspěvků, celkem 16, poslední 19. 11. – pozvánka na ZM 9/2026; počty reakcí obnoveny), `content/fbmonitoring.html` přegenerován, `lastmod` fbmonitoring 2026-11-20.

20. listopadu 2026 (kontrola Zakázek). Hlídač veřejných zakázek pro IČO 00239607 hlásí beze změny 193 výsledků; všech 13 P##V ID z první strany výpisu je ve snímku `zakazky/pecky-zakazky-ids.json` (aktualizováno jen `snapshot_date` a `note`), nová zakázka nepřibyla, `content/zakazky.html` beze změny.

20. listopadu 2026 (kontrola Smluv a Dotací podle Hlídače státu). `content/smlouvy.html`: přidán řádek smlouvy z 12. 11. 2026 (MŠ Mašinka, dotace Středočeského kraje na bezplatné školní stravování, 72 420 Kč). Souhrnná čísla ponechána: skupina Město Pečky u Hlídače státu klesla ze 188 na 160 smluv (105,6 → 98,1 mil. Kč), úřad beze změny (51 smluv, 34 772 846 Kč); pokles podle `smlouvy/README.md` čeká na rozhodnutí. Dotace: v Monitoringu úřední desky (stav 14. 11. 2026) není od smlouvy č. 28/2026 (15. 6. 2026) žádná nová dotace ani dodatek; Hlídač státu nevede žádné dotace poskytnuté městem; `dotace.json` beze změny.

20. listopadu 2026 (Na oběd, opakovaná kontrola). U Stříkačky: přibyl lístek na 20. 11. 2026, zapsán do `naobed/data/hostinec-u-strikacky-pecky/2026-11.json`. Siňorita: stále poslední 19. 11., označeno `--checked`. U Marka a jídelna už měly dnešek.

20. listopadu 2026 (Nové akce ze sociálních sítí, šestý běh podle stavového souboru, ÚPLNÝ s mezerami). Média 5 skupin vizuálně (Mikulášský průvod 6. 12. a Rozsvícení stromu už v Kalendáři; ostatní jídelníčky, otevírací doba, mimo Pečky). Události: OVT, Pečecká desítka (46. ročník 14. 3. 2026, uplynulé), ODS, Pečky virtuálně, Pečky Pečákům, PEČKY město v Polabí – jen uplynulé; školní jídelna a Hasiči záložku Události nemají. Nové akce ani změny provozu nenalezeny. Žádný zdroj není po lhůtě. MEZERY: Události Wok a U Marka (prázdný výstup), Fotky Hasičů a PEČKY město v Polabí (nečteny, příspěvky starší než 6 měsíců), Instagram nemá Události/Fotky.

20. listopadu 2026 (Nové akce ze sociálních sítí, pátý běh podle stavového souboru). Uložené značky první fotky u 12 zbývajících účtů (Studio Anett, Švejnohová, DC Glow, Wok, U Marka, Pečky Pečákům, Pečky virtuálně, školní jídelna, Samer Kebab, Vinotéka, Western Saloon, Zabijačkové speciality); dlaždice Studio Anett vizuálně (nábor a lekce z léta). Poznámka: čtení značky při čekání 3 s vrátilo u 9 účtů stejné nesmyslné číslo, proto je třeba čekat aspoň 7 s a kontrolovat `document.title`. Nové akce ani změny provozu nenalezeny. PO LHŮTĚ: jen Média 5 Facebookových skupin (nečtena); jinak jsou všechny účty ve stavovém souboru v rámci lhůty.

20. listopadu 2026 (Nové akce ze sociálních sítí, čtvrtý běh podle stavového souboru, NEÚPLNÉ jen u zdrojů uvedených níže). Události: 5 skupin a 6 profilů s id (nadcházející žádné). Fotky: Okrašlovací spolek, Pečecká desítka, Pečky NEXT, ZUŠ vizuálně (nic nového; plakát Pečky NEXT „Kdy a kde“ je ze 4. 11.), další 6 účtů (Tenis, ZŠ Kolín, Pečky srdcem, U Stříkačky, OVT, ODS) jen značka první fotky. Nové akce ani změny provozu nenalezeny. PO LHŮTĚ: Fotky restaurací (Samer Kebab, Vinotéka, Western Saloon, Wok, U Marka, Zabijačkové speciality), Studio Anett, Švejnohová, DC Glow, Pečky Pečákům, Pečky virtuálně, školní jídelna a skupin; Události Instagramu se nečtou.

20. listopadu 2026 (Nové akce ze sociálních sítí, třetí běh podle stavového souboru, NEÚPLNÉ). Příspěvky 17 dalších účtů (ZUŠ, Tenis Spartak, Samer Kebab, Vinotéka, Western Saloon, U Stříkačky, ZŠ při ZŠ Kolín, Zabijačkové speciality, Pečky NEXT, Pečky srdcem, PEČKY město v Polabí, OVT, Pečecká desítka, ODS, Pečky virtuálně, Pečky Pečákům, školní jídelna). Žádná nová akce: koncert sv. Cecílie (19. 11.) a Pečecká desítka 13. 3. 2027 už v Kalendáři jsou; příspěvek Pečky srdcem o potravinové sbírce je bez data. Změny provozu nenalezeny. PO LHŮTĚ: Události skupin, Fotky Okrašlovacího spolku a účtů přidaných dnes (ZUŠ, Tenis, ZŠ Kolín, OVT, Pečecká desítka aj.), Události účtů s id.

20. listopadu 2026 (Nové akce ze sociálních sítí, druhý běh podle stavového souboru, NEÚPLNÉ). Fotky AFK (poslední plakát zápas 17. 11., Zlaté pondělí už v Kalendáři), příspěvky Okrašlovacího spolku (poslední 9. 11.), Hasičů (22. 5.) a všech 5 skupin (Lidé pro Pečky, Pravoslavná obec, Hospůdka na hřišti Velké Chvalovice – jen otevírací doba, NAŠE PEČKY – komunita, Máme rádi Pečky – akce jen v Poděbradech). Nové akce ani změny provozu nenalezeny. PO LHŮTĚ: Události skupin, profily s `profile.php?id=` (10), OVTPecky, Pečecká desítka, odspecky.cz, pecky.virtualne, peckypecakum, školní jídelna, FitPečky, PEČKY město v Polabí, Fotky Okrašlovacího spolku.

20. listopadu 2026 (Nové akce ze sociálních sítí, první běh podle `kalendar/nove-akce-stav.json`, NEÚPLNÉ). Zaveden stavový soubor s lhůtami a značkou první fotky (úprava `kalendar/automation-nove-akce.md` a skillu). Fotky na Facebooku projity u 12 účtů a uloženy jejich značky: Město, KS, knihovna, VZC, Pečecké služby, Sokol, Siňorita, NAŠE PEČKY, ZŠ (plakát Rusalka = školní výlet do Národního divadla 16. 12., není veřejná akce), SZM (poslední plakát 7.–8. 11., proběhlo), Spolek rodičů (plakát Advent je z 30. 11. 2025), Pramínek, Volejbal (poslední plakáty proběhlé). Nové akce ani změny provozu nenalezeny. PO LHŮTĚ: Fotky AFK, příspěvky Okrašlovacího spolku, skupiny a profily s id, Hasiči, další účty z O webu dosud ve stavovém souboru chybějící; příští běh začne od nich.

20. listopadu 2026 (Nové akce ze sociálních sítí, navazující běh, NEÚPLNÉ). Doplněné příspěvky: Studio Anett (poslední 27. 8.), Švejnohová (19. 11. gratulace), DC Glow (25. 10.), Wok (2019), U Marka (20. 11. denní menu). Facebook Fotky vizuálně u Města (17. listopad, Den veteránů, pracovní nabídky, nové vedení města) a alt texty u KS, Pečeckých služeb, VZC. Nové akce ani změny provozu nenalezeny. NEPROJITO: Fotky vizuálně u KS, Pečeckých služeb, VZC a ostatních účtů, příspěvky skupin a profilů s id; příští běh začne od nich.

20. listopadu 2026 (Na oběd, odpolední běh). U Marka a školní jídelna už měly dnešek (přeskočeno). Siňorita: nový lístek na 19. 11. 2026 zapsán do `naobed/data/sinorita-pecky/2026-11.json`. U Stříkačky: nejnovější lístek 19. 11. už byl v archivu, bez oznámení, označeno `--checked`. Build OK, řádek „Na oběd“ ve „Stav sekcí“ přepsán.

20. listopadu 2026 (Nové akce ze sociálních sítí a Aktuality města, NEÚPLNÉ). Facebook Události: projito 38 účtů (nadcházející jen Vzdělávací centrum – adventní dílna, Okrašlovací spolek – přednášky 24. 11. a 1. 12., obojí už v Kalendáři; účty bez záložky Události: Samer Kebab, Vinotéka, Western Saloon, Zabijačkové speciality; prázdný výstup: Umárka, Wok, Hasiči). Příspěvky (od 19. 11.): Město, Pečecké služby, KS, knihovna, VZC, Sokol, SZM, ZŠ, Spolek rodičů, Pramínek, AFK, NAŠE PEČKY, Siňorita, Volejbal; Instagramy: 8 z 8 (alt texty dlaždic, bez otevření plakátů). Aktuality města: 3 strany z 3 – nová akce Výstava – Betlémy v Pečkách (18. 11.–31. 12. 2026, Tř. 5. května 294) zapsána do `kalendar/akce.json`; ostatní už v Kalendáři nebo proběhlé. Změny provozu nenalezeny. NEPROJITO: záložka Fotky na Facebooku (všechny účty), příspěvky u zbylých účtů (Studio Anett, Svejnohová, DC Glow, Wok, Umárka, skupiny, profily s id) a ostatní starší příspěvky; příští běh začne od nich.

20. listopadu 2026 (Na oběd, denní běh). U Marka: nové menu 20. 11. 2026 (`naobed/data/u-marka-pecky/2026-11.json`, `menu.json`). Siňorita a Hostinec U Stříkačky: poslední lístek z 19. 11., bez nového menu (označeno jako zkontrolováno). Školní jídelna už měla jídelníček na dnešek. Přegenerováno `/naobed/`, changelog a sitemap.

19. listopadu 2026 (Nové akce ze sociálních sítí, Facebook Fotky). Fotky vizuálně znovu u účtů s příspěvkem od 18. 11. a u hlavních pořadatelů: Město, KS, knihovna, VZC, Pečecké služby (pracovní nabídky, stav vodoměrů), Sokol. Všechny plakáty už v Kalendáři (adventní setkání, rozsvícení stromu, Pohádky a jejich léčivá moc, degustace moldavských vín, Bookstart, adventní dílna, Na konci světa) nebo zrušené/proběhlé (dětské divadlo 15. 11.). Sokol potvrzuje plakátem čtvrteční cvičení pro maminky v 10:00 (15. 10. zrušeno). Nové akce ani změny provozu nenalezeny. Ostatní účty od 18. 11. nové příspěvky nepřidaly, proto jejich Fotky nečteny znovu (poslední průchod 18. 11.).

19. listopadu 2026 (Nové akce ze sociálních sítí, Instagram). Projito všech 8 Instagramů (NAŠE PEČKY, Pečky NEXT, AFK, Hospoda na hřišti, Pramínek, Nejen kavárna u Úřadu, Street People of Pečky, Western Saloon): posledních 5–8 příspěvků včetně popisků a dat, nejnovější 17. 11. 2026 (Pečky NEXT). Nové akce ani změny provozu nenalezeny; AFK 16. 11. oznámil odložené utkání 17. 11. (už proběhlo). Zbývá jen záložka Fotky na Facebooku.

19. listopadu 2026 (Kalendář: čtvrteční Cvičení maminek s dětmi + doprojití Facebook profilů). Na žádost uživatele zapsáno 28 týdenních záznamů `kurz` „Cvičení maminek s dětmi“ (TJ Sokol, Sokolovna, čtvrtek 10:00, 19. 11. 2026 – 24. 6. 2027, bez 24. 12., 31. 12., 4. 2. a 25. 3.), doklad = profil Facebook TJ Sokol Pečky (bez konkrétního příspěvku); 19. 11. s prefixem `[ZRUŠENO!]` (příspěvek Sokola 18. 11.). Termíny po prázdninách jsou odvozené z rozvrhu školního roku, ne potvrzené. `update-kalendar.py`: 28 událostí založeno v Google Kalendáři. Doprojity zbylé Facebook profily s `profile.php?id=` (ZUŠ, Tenis Spartak, Samer Kebab, Vinotéka, Western Saloon): příspěvky i Události bez nové akce. Zůstává neprojito: 8 Instagramů, záložka Fotky.

19. listopadu 2026 (Nové akce ze sociálních sítí, druhý průchod téhož dne, NEÚPLNÉ). Doprojito příspěvky u FitPečky, SZM, Studia Anett, Svejnohové, DC Glow, Wok (obsah nedostupný), Pečky virtuálně, Polabí a všech 5 skupin — nové akce ani změny provozu nenalezeny. Zjištěno: čtvrteční cvičení maminek s dětmi v 10:00 (TJ Sokol, Facebook 4. 11. a 18. 11.) v Kalendáři chybí (je jen pondělní „Rodiče a děti“ z rozvrhu v novinách) — čeká na rozhodnutí uživatele. NEPROJITO: všech 8 Instagramů, 5 profilů s `profile.php?id=`, záložka Fotky.

19. listopadu 2026 (Nové akce ze sociálních sítí, automatický běh, NEÚPLNÉ — čteno od 18. 11. 2026). Projito 36 z 52 účtů: Události u Města, KS, knihovny, VZC a Pečeckých služeb; příspěvky u Města, Pečeckých služeb, KS, knihovny, Sokola, ZŠ (obě stránky), Pramínku, Spolku rodičů, U Marka, Siňority, U Střikačky, NAŠE PEČKY, OVT, ODS, Hasičů, Zabijačkových specialit, Pečky NEXT, Pečky srdcem, okrašlovacího spolku, AFK, Desítky, Pečky Pečákům, školní jídelny a volejbalu. Nové akce nenalezeny; nadcházející (Bookstart 19. 11., Nedělní adventní dílna 22. 11.) už v Kalendáři. Sokol 18. 11. oznámil zrušení pravidelného cvičení maminek s dětmi 19. 11. — v Kalendáři není, beze změny. Zastupitelstvo 9/2026 (25. 11.) v Kalendáři je. Změny provozu nenalezeny. Soubory v repu beze změny kromě tohoto záznamu a řádku Kalendář ve „Stav sekcí“. NEPROJITO — příští běh začne od nich: všech 8 Instagramů; všech 5 skupin; Facebook účty FitPečky, SZM, Studio Anett, Svejnohova, DC Glow, Wok, Pečky virtuálně, Polabí, 5 profilů s `profile.php?id=` (100047289323273, 100057429309940, 100057698946750, 100063838821152, 100064156623836); záložka Fotky u všech účtů.

18. listopadu 2026 (Jednání: obrázek pro sociální sítě u budoucího zastupitelstva). `/jednani/insta.html` u zasedání, které ještě neproběhlo, ukazuje den v týdnu, čas a místo (jako banner na Domů), body jako na Domů (jen tučné názvy bez vysvětlivek) a tlačítko „Živé vysílání od 16:30 na YouTube“ (jen je-li známý odkaz na livestream). Data: pole `dom` v `jednani/insta.json` (`_jednani_insta_json()`, nový `_zm_temata_li()` ve `scripts/build.py`), vzhled `content/jednani-insta.html`. Na Domů je navíc titulek bloku avatarů přejmenovaný na „Zastupitelé města“.

18. listopadu 2026 (nová stránka Úkoly z usnesení). `/usneseni/ukoly.html` (`content/usneseni-ukoly.html`, `EXTRA_PAGES` ve `scripts/build.py`): tabulka Úkol · Termín · Stav pro 256 usnesení se slovesem „ukládá“ nebo „pověřuje“ (8 otevřených), seskupená podle odpovědné osoby, filtr hledání a „Skrýt ukončené“ (výchozí zapnuto); číslo usnesení vede na detail na usneseni.cz. Odkaz v „Související“ na `/usneseni/`, řádek v tabulce sekcí v `CLAUDE.md`, popis v `usneseni/README.md`.

18. listopadu 2026 (Usnesení: zodpovídá a termín). Karta přijatého usnesení má řádek „Zodpovídá · Termín · Ukončeno“ z detailu na usneseni.cz. Nový soubor `usneseni/terminy.json` (2 849 usnesení; 2 025 se zodpovědnou osobou, 824 s termínem „ihned“) generuje `update-hlasovani.py` z archivu; usnesení novější než archiv doplňuje `usneseni/terminy-rucne.json` (6 z ZM 8/2026). Doplněno ručně z detailů na usneseni.cz (26 usnesení ZM 8/2026, ZM 6/2026 a RM 28–33/2026; po šesti detailech se objevilo ověření Cloudflare, bez obcházení se pokračovalo o něco později po pauzách mezi stránkami); UZ-37-6/26 zdroj zodpovědnou osobu neuvádí. Všechna usnesení mají termín. Zavedena průběžná obnova otevřených usnesení (nový krok 5c v `jednani/automation-kontrola-usneseni-cz.md`, `usneseni/obnovit-terminy.py`, `usneseni/terminy-capture.js`, údaje v `usneseni/terminy-stazene.json` s přednostním použitím před archivem, nahradilo `terminy-rucne.json`); první běh stáhl 54 otevřených usnesení, u 34 přibylo datum ukončení (25 z ZM 8/2026), zbývá 20 otevřených. Řádek „Zodpovídá · Termín“ je i na kartě `/usneseni/insta.html`. Upraveno `content/usneseni.html` (uTermin, CSS), `content/usneseni-insta.html`, `usneseni/README.md`, řádek Usnesení ve „Stav sekcí“.

18. listopadu 2026 (kontrola Jednání, bez změny obsahu). Na usneseni.cz nepřibylo nové jednání ani zápis: RM 41/2026 (16. 11. 2026) má stále jen Pozvánku, poslední se zápisem je RM 40/2026. ZM 8/2026 má video i všech 17 časových značek, další ZM není naplánované. Úřední deska (pecky.cz/office/board) odpovídá archivu: zápis z ustavujícího ZM 4. 11. 2026 a záměr pronájmu ochozu vodárenské věže (10.–26. 11. 2026) jsou už zapsané (Prostory, UR-341-40/26). Spuštěno update-pozemky.py, update-kalendar.py (beze změny, Google kalendář aktuální), absence.py a update-prostory.py bez věcných změn; build OK. Změněn jen řádek Jednání, Prostory a Tělocvična ve „Stav sekcí“ (datum kontroly).

18. listopadu 2026 (Tělocvična, samostatná kontrola). Projita jednání po RM 40/2026: ZM 8/2026 (4. 11., ustavující; volby orgánů, odměny, bez bodu ke stavbě) a RM 41/2026 (16. 11., zatím jen Pozvánka; bod 3 „Aktuální informace vedení města“ bez obsahu, žádný jiný bod se stavbou nesouvisí). `content/telocvicna.html` beze změny, řádek Tělocvična ve „Stav sekcí“ beze změny (kontrola 18. 11. už zapsána).

18. listopadu 2026 (Nové akce ze sociálních sítí, třetí průchod téhož dne: záložka Fotky). Fotky vizuálně projité u všech Facebook účtů, které záložku mají (36 stránek) a ve všech 5 skupinách (Multimédia): nejnovější dlaždice, plakáty otevřeny tam, kde mohly nést akci (Vzdělávací centrum – Tak trochu vánoční keramika; knihovna – výstava obrazů Na konci světa; Hospůdka na hřišti – Mikulášský průvod 6. 12.; Spolek rodičů – Advent z roku 2025; AFK – fotbalové zvánky). Nové akce nenalezeny: keramika, výstava Přibové i Mikulášský průvod už v Kalendáři jsou; zvánky AFK jsou zápasy bez záznamu v Kalendáři (nejbližší 17. 11. proběhl). Změny provozu nenalezeny. Soubory v repu beze změny kromě tohoto záznamu. Instagram nemá samostatnou záložku fotek (příspěvky projity dříve). Zbývají jen Události u účtů, které záložku nemají (viz níže).

18. listopadu 2026 (Nové akce ze sociálních sítí, opakovaný běh téhož dne, primárně dosud nekontrolované účty; čteno od 16. 11. 2026, NEÚPLNÉ jen u Fotek a pár Událostí). Projito: příspěvky u všech Facebook stránek a skupin (všech 5 skupin, účtů s profilem Pečky NEXT/srdcem/Lidé pro Pečky, podniků, spolků, škol, Hasičů, AFK, Pečeckých služeb i U Marka, Siňority, Wok); všech 8 Instagramů (popisky a data posledních 5–6 příspěvků). Fotky vizuálně jen u Města, KS a Pečeckých služeb (nejnovější dlaždice). Nové akce nenalezeny; ověřeno, že Krabice od bot (23. 11. – 7. 12.), Hospodský kvíz, Bookstart 19. 11., Nedělní adventní dílna 22. 11. a rozsvícení stromu 28. 11. už v Kalendáři jsou. Změny provozu nenalezeny. Soubory v repu beze změny kromě tohoto záznamu a řádku Kalendář ve „Stav sekcí“ (datum kontroly). NEPROJITO: Události u Pečeckých služeb, Hasičů, U Marka, Siňority, Wok, Samer Kebab, Vinotéky, Zabijačkových specialit, ZŠ a školní jídelny (záložka neexistuje/nenačtena); Fotky u všech ostatních účtů a skupin.

18. listopadu 2026 (Nové akce ze sociálních sítí, automatický běh, NEÚPLNÉ — čteno od 16. 11. 2026). Projito: záložka Události u všech Facebook stránek a skupin, které ji mají (profily s `/p/…` přes `profile.php?id=`); příspěvky u Města, KS, knihovny, VZC a Pečeckých služeb. Nová akce: Nedělní adventní dílna (VZC, 22. 11. 2026, 16:00–17:30, Facebook Událost) zapsána do `kalendar/akce.json`; ostatní nadcházející (Bookstart 19. 11., Pouť do Říma 24. 11., Okřídlená svatba 1. 12., Adventní setkání VCh 28. 11.) už v Kalendáři. Změny provozu nenalezeny. `update-kalendar.py`: nová událost založena v Google Kalendáři. NEPROJITO — příští běh začne od nich: události u Pečeckých služeb, Hasičů, U Marka, Siňority, Wok, Samer Kebab, Vinotéky, Zabijačkových specialit, ZŠ a školní jídelny (záložka nenačtena/neexistuje); příspěvky u všech ostatních účtů a skupin; fotky u všech účtů; všech 8 Instagramů.

18. listopadu 2026 (kontrola Jednání, bez změny obsahu). Na usneseni.cz nepřibylo nové jednání ani zápis: RM 41/2026 (16. 11. 2026) má stále jen Pozvánku, poslední se zápisem je RM 40/2026. ZM 8/2026 má video i všech 17 časových značek, další ZM není naplánované. Úřední deska (pecky.cz/office/board) odpovídá archivu: zápis z ustavujícího ZM 4. 11. 2026 a záměr pronájmu ochozu vodárenské věže (10.–26. 11. 2026) jsou už zapsané (Prostory, UR-341-40/26). Spuštěno update-pozemky.py, update-kalendar.py (beze změny, Google kalendář aktuální), absence.py a update-prostory.py bez věcných změn; build OK. Změněn jen řádek Jednání, Prostory a Tělocvična ve „Stav sekcí“ (datum kontroly).

18. listopadu 2026 (Na oběd, automatický běh). U Marka: nové menu 18. 11. 2026 přepsáno do `naobed/data/u-marka-pecky/2026-11.json`. Siňorita (poslední lístek 12. 11.) a U Stříkačky (poslední 13. 11.) bez nového menu, označeny jako zkontrolované. Školní jídelna už měla jídelníček pro dnešek (přeskočeno). Oznámení místo menu nebylo ověřováno (hlavní stránka profilu se nekontrolovala).

18. listopadu 2026 (Nové akce ze sociálních sítí, oprava předchozího průchodu na upozornění uživatele). Adresy tvaru `facebook.com/p/<název>-<id>/events` (okrašlovací spolek, PEČKY město v Polabí, Hasiči JPO II, AFK Pečky) přesměrují na obecný přehled událostí Facebooku, proto výpisy Událostí z 17. 11. u těchto čtyř účtů neplatily. Znovu přečteno přes `profile.php?id=<id>&sk=events` (u okrašlovacího spolku přes menu Další → Události): okrašlovací spolek má 2 nadcházející události (Pouť do Říma 24. 11., Okřídlená svatba 1. 12.), obě už v Kalendáři; Polabí a AFK mají jen uplynulé; Hasiči stránku Události nenačetli (bez záložky). Okrašlovací spolek: příspěvky (poslední 9. 11.) a fotky bez nové akce. Nové akce nenalezeny, soubory v repu beze změny kromě tohoto záznamu. Do příště: pro účty s URL `/p/…` používat `profile.php?id=`.

17. listopadu 2026 (Nové akce ze sociálních sítí, opakovaný průchod téhož dne na žádost; čteno od 16. 11. 2026, ÚPLNÉ kromě Fotek). Projito 52 z 52 účtů: záložka Události u všech stránek a skupin, kde existuje (u profilů bez záložky — U Marka, Siňorita, ZŠ Pečky, školní jídelna, Hasiči, Wok, Western Saloon, Samer Kebab, Zabijačkové speciality, Vinotéka — prázdný výstup), příspěvky u všech Facebooků a skupin, všech 8 Instagramů (popisky a data posledních 6 příspěvků); záložka Fotky vizuálně u Města, KS, knihovny, VZC, Sokola, ZŠ, ZUŠ, Pramínku a Pečeckých služeb. NEPROJITO: Fotky u ostatních účtů (okrašlovací spolek bez dlaždic, AFK, OVT, Desítka, FitPečky, SZM, Hasiči, uskupení, podniky, Spolek rodičů, volejbal, skupiny). Nové akce nenalezeny; nadcházející Pohádky a jejich léčivá moc (ČKA, KS), Pouť do Říma 24. 11., koncert sv. Cecílie 19. 11. (ZUŠ), Bookstart 19. 11., rozsvícení stromu 28. 11. už v Kalendáři. `kalendar/akce.json`: Rozsvícení vánočního stromu ve Velkých Chvalovicích doplněno o doklad (příspěvek KS 16. 11.). Změny provozu nenalezeny (knihovna zavřena 16. 11. jen jednorázově, už proběhlo). `update-kalendar.py`: Google Kalendář beze změny. `README.md`: řádek Kalendář.

17. listopadu 2026 (Nové akce ze sociálních sítí, automatický běh, NEÚPLNÉ — projito 14 z 52 účtů; čteno od 16. 11. 2026). Projito: záložka Události u Města, KS, knihovny, VZC, NAŠE PEČKY, Sokola, Pramínku, ODS, Pečky Pečákům, volejbalu, okrašlovacího spolku, Spolku rodičů, Desítky; příspěvky u Města (poslední 16. 11., sdílený příspěvek k 17. listopadu, bez akce) a Pečeckých služeb (poslední 5. 11., bez změny provozu). Jediná nadcházející událost: Bookstart 19. 11. (knihovna), už v Kalendáři; ostatní uvedené události jsou uplynulé. NEPROJITO: Události u zbylých účtů, příspěvky a fotky u všech kromě dvou výše uvedených, všech 8 Instagramů a skupin — příští běh začne od nich. Nové akce nenalezeny (projito 14 z 52), změny provozu nenalezeny. Soubory v repu beze změny kromě tohoto záznamu.

16. listopadu 2026 (Nové akce ze sociálních sítí, automatický běh po úplném průchodu téhož dne ráno; čteno od 16. 11. 2026, NEÚPLNÉ — projito 10 z 52 účtů). Projito: záložka Události u Města, KS, knihovny, VZC, Pramínku, NAŠE PEČKY, Pečeckých služeb (prázdný výstup), Sokola, Desítky, OVT; příspěvky u Města (poslední 13. 11., sdílená výzva k pomoci, bez akce) a Pečeckých služeb (poslední 5. 11., bez změny provozu). Jediná nadcházející událost: Bookstart 19. 11. (knihovna), už v Kalendáři. NEPROJITO: Události u ostatních 42 účtů, příspěvky a fotky u všech kromě dvou výše uvedených, všech 8 Instagramů — úplný průchod proběhl dnes dříve (viz záznam níže), od jeho konce nebylo co číst. Nové akce nenalezeny (projito 10 z 52), změny provozu nenalezeny. Soubory v repu beze změny kromě tohoto záznamu.

16. listopadu 2026 (Nové akce ze sociálních sítí, dokončení průchodu na žádost; čteno od 13. 11. 2026, ÚPLNÉ). Doplněno k záznamu níže: Projito 52 z 52 účtů (44 Facebooků a skupin, 8 Instagramů) — u každé stránky Události (nebo zjištěno, že záložka neexistuje: ZŠ Pečky, Hasiči JPO II, Siňorita, U Marka, Wok, Samer Kebab, Zabijačkové speciality, Vinotéka, Spartak, školní jídelna, Western Saloon), příspěvky a Fotky (u skupin Multimédia). Wok a Western Saloon vracejí „Obsah teď není dostupný“ (bez veřejného obsahu), DC Glow bez příspěvků v textovém čtení, ale fotky načteny. Mimo záznam níže nalezeno: nic dalšího k zapsání — fotky Města, KS, knihovny, VZC, Sokola, ZŠ, ZUŠ, Spolku rodičů (plakát Adventu je z roku 2025), okrašlovacího spolku, uskupení a podniků bez nové akce; jídelní lístky (U Marka, Siňorita, U Stříkačky, jídelna), zápasy AFK, bohoslužby, otevírací doba Hospůdky (15. a 16. 11.), Zabijačkové hody v Nové Pace, týdenní přehled MAS Podlipansko (jen obrázky, regionální) vynechány. Změny provozu nenalezeny.

16. listopadu 2026 (Nové akce ze sociálních sítí, ruční spuštění po neúplném běhu z 15. 11.; čteno od 13. 11. 2026, NEÚPLNÉ). Projito: všech 8 Instagramů (posledních 5–6 příspěvků, popisky i data); záložka Události u Sokola, volejbalu, Spolku rodičů, ODS, Pečky Pečákům, AFK, Pečky virtuálně, Pečky v Polabí, DC Glow, Studia Anett, okrašlovacího spolku, 5 skupin a profilů Vinotéka, Spartak, ZUŠ; příspěvky u Sokola, VZC (plakát vizuálně), ZŠ, NAŠE PEČKY, skupiny Máme rádi Pečky (plakát vizuálně), Hasičů, školní jídelny, ODS, Pečky Pečákům, Desítky, OVT, FitPečky, volejbalu, okrašlovacího spolku. NEPROJITO: záložka Fotky u většiny účtů, příspěvky u Wok, U Marka, Siňority, Studia Anett, DC Glow, Spartaku, ZUŠ, Pečky virtuálně, Pečky v Polabí, Švejnohové, Pečky NEXT, Pečky Srdcem a skupin kromě Máme rádi Pečky; Události nejdou načíst u ZŠ Pečky, Hasičů JPO II, Siňority, Zabijačkových specialit, Vinotéky, Samer Kebabu a Spartaku (stránka bez záložky). `kalendar/akce.json`: přidáno 7 termínů kurzu Latina pro ženy (Taneční škola Let's dance, KS Pečky, úterky 20:15–21:15, 1., 8., 15. 12. 2026 a 5., 12., 19., 26. 1. 2027; plakát ve skupině Máme rádi Pečky, 15. 11.) a akce Tak trochu vánoční keramika 5. 12. 2026 16:00–18:00 ve VZC (plakát VZC, 450 Kč; termín 14. 11. už proběhl); zápis proběhl skriptem místo nástroje Edit. Zrušené Dětské divadlo 15. 11. už v Kalendáři bylo. Změny provozu nenalezeny. `update-kalendar.py` zapsal 8 operací do Google Kalendáře. `README.md`: řádek Kalendář ve „Stav sekcí“.

16. listopadu 2026 (kontrola sociálních sítí, automatický běh, NEÚPLNÁ). Přečteno 19 Facebooků a skupin (od „Máme rádi Pečky“ po Švejnohovou v pořadí seznamu), pak se dávkové čtení v Chrome zastavilo (`browser_batch` nebyl schválen) a běh nepokračoval. `content/owebu.html`: změněno 12 záznamů — počty: skupina Pravoslavná obec Dobřichov-Pečky 364 → 383 členů, zabijačkové speciality 4,5 → 4,6 tis., okrašlovací spolek 81 → 82; nová aktivita u 11 účtů (např. Máme rádi Pečky 15. 11., Pečky-Virtuálně 13. 11., U Marka 14. 11., NAŠE PEČKY a Švejnohová 14. 11., Město Pečky 13. 11.). Beze změny: SZM, Vinotéka, Western Saloon (od 18. 12. 2024 neaktivní), Wok (datum nelze přečíst), Desítka, OVT, FitPečky. NEPROJITO: zbylých cca 37 účtů (Hasiči, Pramínek, VZC, Pečecké služby, AFK, skupiny, Instagramy, YouTube) — příští běh začne od Hasičů. `jednani/update-youtube.py`: zhlédnutí ZM 9 971 (34 záznamů, beze změny čísel). Akce pro Kalendář řeší skill `DoPecek-nove-akce-check`.
15. listopadu 2026 (Nové akce ze sociálních sítí, automatický běh, NEÚPLNÉ; čteno od 13. 11. 2026). Projito jen část účtů: záložka Události u Města, KS, knihovny, Pramínku, VZC, NAŠE PEČKY, Švejnohové, Desítky, OVT, FitPečky, SZM; příspěvky u Města, KS (plakát „Dětské divadlo ZRUŠENO“ 15. 11. – v `kalendar/akce.json` už zapsáno), Pečeckých služeb, Pramínku a knihovny (nový je jen Bookstart 19. 11., už v Kalendáři). NEPROJITO: Události u zbylých stránek a skupin (profily s `profile.php?id=` vrátily prázdný výstup), příspěvky a fotky u všech ostatních účtů, všech 8 Instagramů — příští běh začne od nich. Nové akce nenalezeny (projito jen část z 52 účtů), změny provozu nenalezeny. `README.md`: datum kontroly Kalendáře. `kalendar/akce.json` beze změny.

14. listopadu 2026 (týdenní kontrola zdrojů). Jednání: `jednani/pecky-jednani.json` – RM 40/2026 doplněn zápis, 4 usnesení (UR-340 až UR-343-40/26), docházka a délky bodů, zamítnutý návrh AlzaBox (0:7); nová RM 41/2026 (16. 11. 2026, jen Pozvánka, 20 bodů); ZM 8/2026 časové značky videa u 17 bodů; `jednani/archive/` – RM 40 přepsána zápisem (RM 41 do archivu až se zápisem); `shrnuti/2026-11-09-rada.md` přepsáno podle zápisu, nové `2026-11-16-rada.md`; přepočteny `absence.json`, pozemky, `usneseni/neprijata.json`, kalendář (RM 40 upravena, RM 41 založena, Google sync proběhl). Prostory: ochoz vodárenské věže – událost UR-341-40/26 (záměr 2027, deska 500493), `na_programu` smazáno. Tělocvična: nový řádek 9. 11. 2026 (RM 40, bod 3). Úřední deska: 5 nových dokumentů v `2026.txt` a přílohy (1 937 záznamů). Smlouvy: 188 / 105,6 mil. Kč (úřad 51), 2 nové smlouvy. Zakázky, Noviny (poslední 11/2026), komise, školská rada, výbory, Facebook monitoring, Aktuality města a Pečeckých služeb: beze změny. Zhlédnutí ZM na YouTube 9 971. Sociální sítě (účty FB/IG/YT) tento běh nezkontrolovány.

18. listopadu 2026 (Jednání: kontrola usneseni.cz, ruční běh). `jednani/pecky-jednani.json`: nový záznam ZM 9/2026 (25. 11. 2026, 16:30, Kulturní dům) s programem z Pozvánky (18 bodů, rutinní body označeny) a `links.livestream` (youtube.com/live/Q-MbEdYt7lM, ověřeno na úřední desce — příloha „pozvánka s YouTube“ k pozvánce z 18. 11. 2026 — i na YouTube: název „ZM Pečky č. 9/2026, 25. 11. 2026, 16:30“, start 25. 11. 16:30); `meta` přepočtena (300 jednání). `jednani/shrnuti/2026-11-25-zastupitelstvo.md`: shrnutí podle programu. Kalendář (`kalendar/udalosti.json`, `.ics`) přegenerován a synchronizován s Googlem (nová událost ZM 9/2026). Pozemky: parc. 1468/170 (k. ú. Pečky) má odkaz v `parcely-odkazy.json`. RM 41/2026 zatím bez zápisu a usnesení. Docházka beze změny (`absence.json`), Prostory a Tělocvična zkontrolovány beze změny, YouTube: bez nového videa (mezera u ZM 3/2026 trvá), archiv `jednani/archive/`: ZM 9 a RM 41 se uloží po zveřejnění zápisu.

18. listopadu 2026 (Usnesení: chip u nepřijatých). Také nedůležité body (třída `u-card--nedul`) mají nadpis v řádku karty netučně; README doplněno. `content/usneseni.html`: sbalená karta nepřijatého návrhu má v řádku chip „Nepřijato“. `usneseni/README.md`: doplněno. Restrukturalizace, ve „Stavu sekcí“ beze změny.

14. listopadu 2026 (Usnesení: jména hlasujících u ZM 8/2026). `usneseni/hlasovani.json`: přegenerováno z archivu, přibylo 35 usnesení ZM 8/2026 (celkem 468) a nepřijaté návrhy (`neprijata.json`, 86). `jednani/scripts/archive_parse.py`: dělení jmen čárkou už neodděluje titul za jménem („Mgr. Petr Zavřel, LL.M.“ se dříve rozpadlo na dva zastupitele); `jednani/archive/2026-11-04-zastupitelstvo-ac135779.json`: 71 seznamů jmen opraveno stejně. Počty jmen u všech usnesení ZM od 1/2026 se shodují s počty hlasů v `pecky-jednani.json`.

14. listopadu 2026 (Usnesení: načítání po dávkách). `content/usneseni.html`: výpis se vykresluje po 20 jednáních, tlačítko „Zobrazit starší“ přidává další; hledání a odkazy na konkrétní usnesení vykreslí vše potřebné. `usneseni/README.md`: doplněn popis. Restrukturalizace, ve „Stavu sekcí“ beze změny.

14. listopadu 2026 (Usnesení: zrušen postranní strom let a měsíců). `content/usneseni.html`: odstraněn strom a výběr měsíce, výpis ukazuje všechna rozhodnutí v jednom seznamu seskupená podle jednání; hash `#RRRR-MM` se ignoruje. `usneseni/README.md`: sekce o stromu nahrazena popisem výpisu. Restrukturalizace, ve „Stavu sekcí“ beze změny.

13. listopadu 2026 (Kalendář: zápasy AFK Pečky, ruční běh). `kalendar/afk-zapasy.json`: nově stažený rozpis všech 7 týmů (101 zápasů, z toho 48 v Pečkách; v souboru předtím 88), nové výsledky a přeložení zápasu Starší přípravky TJ Kouřim – AFK Pečky 2. 11. z 17:00 na 16:20. `kalendar/scripts/fetch-afk-zapasy.py`: web klubu u A týmu a dalších týmů vypisuje stejný zápas dvakrát až třikrát pod různými id, skript proto zápasy slučuje podle dne a týmů (přednost má už známé id). `kalendar/udalosti.json`, `kalendar/kalendar.ics`, Google Kalendář: 8 událostí přidáno, 10 upraveno, 1 smazána (duplicita Starších žáků TJ Pátek). Build proběhl, PečkyBot data přegenerována.

13. listopadu 2026 (Nové akce ze sociálních sítí, doplňující průchod téhož dne po neúplném běhu, na žádost). Projito: záložka Události u všech stránek a skupin, kde existuje (Město, KS, knihovna, Pramínek, Sokol, VZC, NAŠE PEČKY, ODS, Pečky Pečákům, okrašlovací spolek, AFK, OVT, Desítka, FitPečky, Spolek rodičů, volejbal, SŽM, ZUŠ, Spartak, U Stříkačky, ZŠ Kolín, Pečky NEXT, Pečky Srdcem, DSA, DC Glow, 5 skupin, Pečky v Polabí, Pečky virtuálně, Švejnohová); všech 8 Instagramů (posledních 8 příspěvků, data a popisky; plakát přečten u Hospody na hřišti); záložka Fotky u Města, KS, knihovny, Pramínku, ZŠ, VZC, Sokola, Pečeckých služeb, okrašlovacího spolku a Multimédia u skupin Hospůdka na hřišti a NAŠE PEČKY (skupina Máme rádi Pečky se nenačetla). Neprojito: Fotky u zbylých stránek (AFK, Hasiči, OVT, Desítka, FitPečky, Wok, U Marka, politická uskupení, SŽM, Spolek rodičů, volejbal, ZUŠ aj.) a Multimédia skupiny Máme rádi Pečky. `kalendar/akce.json`: Mikulášský průvod 6. 12. opraven podle plakátu Hospůdky na hřišti — sraz 16:30 u hřiště ve Velkých Chvalovicích (původně 16:00 „Pečky“ podle události na Facebooku), doplněny podrobnosti (balíčky 150 Kč objednat do 4. 12., kotlíkový guláš); nové akce nenalezeny, ostatní nalezené akce (Bookstart 19. 11., Komunitní kavárna 15. 11., přednášky okrašlovacího spolku 24. 11. a 1. 12., Silvestr 31. 12.) v Kalendáři už jsou. Instagram: nic nového mimo Silvestra. Google Kalendář: první synchronizace skončila chybou 410, druhé spuštění hlásí shodu.

13. listopadu 2026 (Nové akce ze sociálních sítí, automatický běh, NEÚPLNÉ; čteno od 12. 11. 2026). Projito: příspěvky na úvodní straně 49 Facebook stránek a skupin (všechny z aktuálního seznamu kromě záložek níže), u Města, KS, Pečeckých služeb, Pramínku, ZŠ a Pečky NEXT i obrázky příspěvků; Události u Města Pečky a skupiny Máme rádi Pečky. NEPROJITO: všech 8 Instagramů (AFK, Hospoda na hřišti, Pramínek, NAŠE PEČKY, Nejen kavárna u Úřadu, Pečky NEXT, Street people of Pečky, Western Saloon), záložka Fotky u všech účtů, záložka Události u většiny stránek a skupin — příští běh začne od nich. `kalendar/akce.json`: přidány 2 akce — Andělské tvoření 13. 11. 16:00–19:00 v Komunitním centru Pramínek v Dobřichově (plakát v příspěvku Pramínku z 13. 11.) a Mikulášský průvod 6. 12. 16:00 v Pečkách (událost Lenky Duškové sdílená ve skupině Máme rádi Pečky, místo bez upřesnění); `update-kalendar.py` je zapsal i do Google Kalendáře. Vynecháno: Zabijačkové hody v Boru u Tachova, zápasy AFK, jídelní lístky, příspěvek Města „Pomáhejme společně“ (bez data akce). Knihovna je 16. 11. uzavřena (příspěvek z 9. 11.), není to generovaný provoz, nezapsáno. Změny provozu: žádné nalezeny. `README.md`: řádek Kalendář ve „Stav sekcí“.

14. listopadu 2026 (Na oběd, ruční běh). `naobed/data/u-marka-pecky/2026-11.json`: přidáno denní menu 14. 11. 2026 (přepis z lístku na Facebooku). `naobed/data/skolni-jidelna-pecky/`: skriptem přibyly dny 16., 18., 19. a 20. 11. 2026. Siňorita (poslední lístek 12. 11.) a U Stříkačky (13. 11.) bez nového menu, označeno jako zkontrolováno (`naobed/menu.json`). `/naobed/` přegenerováno buildem.

13. listopadu 2026 (Na oběd, automatický běh). `naobed/data/u-marka-pecky/2026-11.json` a `naobed/data/hostinec-u-strikacky-pecky/2026-11.json`: přidáno denní menu 13. 11. 2026 (přepis z lístku na Facebooku). Siňorita: nejnovější lístek je z 12. 11. 2026, označeno jako zkontrolováno (`naobed/menu.json`). Školní jídelna už měla dnešní jídelníček. `/naobed/` přegenerováno buildem.

12. listopadu 2026 (Nové akce ze sociálních sítí, automatický běh, druhý průchod téhož dne po neúplném běhu z 11. 11.; čteno od 10. 11. 2026). Projito 52 z 52 účtů (44 Facebook stránek a skupin, 8 Instagramů): Facebook stránky a skupiny — události, příspěvky i fotky (u skupin záložka Multimédia); Instagram — posledních 5 příspěvků včetně popisků (záložka Fotky u Instagramu neexistuje). Mezery: Událostí nemají stránky Pečecké služby, ZŠ Pečky, školní jídelna, U Marka, Wok, Siňorita, Western Saloon, Samer Kebab (záložka prázdná/neexistuje); u Hasičů JPO II se záložka Fotky nepodařilo otevřít jinak než přes přesměrovaný odkaz (náhled shora, bez nových fotek); plakáty se z mřížky fotek četly jen u dlaždic novějších než 10. 11. `kalendar/akce.json`: přidány 3 akce — Setkání s vedením školy 2. 12. 16:30 v Kulturním domě (plakát ZŠ Pečky na Facebooku, 11. 11.), Muzikálový koktejl 13. 2. 2027 19:00 v Kulturním domě (plakát ve skupině Máme rádi Pečky, 12. 11.; pořadatel plakát nejmenuje, na pecky.cz oznámení zatím není) a Bodystyling celého těla s ohledem na diastázu 12. 11. 10:00 v sokolovně (událost ve skupině Máme rádi Pečky); `update-kalendar.py` je zapsal i do Google Kalendáře. Vynecháno: jídelní lístky (U Marka, Siňorita, U Stříkačky, školní jídelna), zápasy AFK (řeší `fetch-afk-zapasy.py`), šipkový turnaj Velké Chvalovice 11. 11. (proběhl), pravoslavné bohoslužby v Dobřichově, zimní otevírací doba Hospůdky na hřišti Velké Chvalovice, vzpomínkové příspěvky ke Dni válečných veteránů. Změny provozu: žádné nalezeny. `README.md`: datum kontroly Kalendáře.

12. listopadu 2026 (Na oběd, automatický běh). `naobed/data/u-marka-pecky/2026-11.json` a `naobed/data/sinorita-pecky/2026-11.json`: přidáno denní menu 12. 11. 2026 (přepis z lístku na Facebooku); U Stříkačky: při opakované kontrole (lístek se na Facebooku objevil až později) přidáno i jeho menu 12. 11. 2026 do `naobed/data/hostinec-u-strikacky-pecky/2026-11.json`; školní jídelna už měla dnešní jídelníček. `naobed/menu.json`: aktualizováno `date`/`checked`. `README.md`: přepsán řádek „Na oběd“ ve „Stav sekcí“.

11. listopadu 2026 (Nové akce ze sociálních sítí, automatický běh, NEÚPLNÉ). Projito: Facebook Události u všech stránek a 5 skupin (kde existují; Pečecké služby, U Marka, Wok, Hasiči, ZŠ, školní jídelna, Siňorita, Vinotéka, Western Saloon, Samer Kebab, Zabijačkové speciality bez záložky Události), příspěvky od 10. 11. u 14 účtů (Město, Pečecké služby, KS, knihovna, Pramínek, U Stříkačky, Siňorita, Máme rádi Pečky, Vzdělávací centrum, Sokol, okrašlovací spolek, ZUŠ, ZŠ, NAŠE PEČKY). NEPROJITO: záložka Fotky u všech účtů, všech 8 Instagramů, příspěvky u zbylých Facebooků a skupin (AFK, Hasiči, OVT, Desítka, FitPečky, Wok, U Marka, ODS, Pečky NEXT, Pečky Srdcem, Pečky Pečákům, SŽM, Spolek rodičů, TJ volejbal, ZŠ Kolín, skupiny) — příští běh začne od nich. `kalendar/akce.json`: přidány 4 akce — vánoční koncert žáků ZUŠ 15. 12. a vánoční koncert Small Bandu 18. 12. (doklady z pecky.cz, aktuality města z 10. 11.) a Tak trochu vánoční keramika ve Vzdělávacím centru 14. 11. a 5. 12. (plakát na Facebooku, 10. 11.); `update-kalendar.py` zapsal 4 události i do Google Kalendáře. Vynecháno: Klub mladého diváka – Rusalka 16. 12. (představení v Národním divadle v Praze), koncert Turbo + Elán v Křeseticích. Změny provozu: žádné nalezeny. `README.md`: řádek Kalendář ve „Stav sekcí“.

11. listopadu 2026 (O webu, čtvrtý průchod sociálních sítí, ručně vyvolaný jako test přepsaného postupu `o-webu/automation-socialni-site.md` a skriptu `o-webu/socialni-site-prehled.py`). `content/owebu.html`: Pravoslavná obec 361→364 členů, streetpeopleofpecky 1 195→1 194; nová data příspěvků — Vinotéka Pečky 11. 11. (dřív 30. 10.), ODS a nezávislí 11. 11. (dřív 5. 11.), ZŠ Pečky 11. 11.; ostatní účty (46 Facebooků a skupin, 7 Instagramů, YouTube) beze změny. Postup se ukázal funkční: přehled účtů skriptem, Facebook jedním JS (`creation_time`), Instagram jedním JS s `.click()` + `history.back()` přes dlaždice. Poznámky: u skupiny Máme rádi Pečky `creation_time` tentokrát dalo 10. 11. místo 11. 11. (feed skupiny se mění), zapsáno zůstává novější 11. 11.; u streetpeopleofpecky první `<time>` dlaždic dává 22. 8., na webu zůstává 27. 8. z dřívějšího průchodu (nepodařilo se ověřit). Zhlédnutí záznamů ZM 9 954→9 959 (`jednani/update-youtube.py`). `README.md`: řádek O webu ve „Stav sekcí“.

11. listopadu 2026 (O webu, třetí průchod sociálních sítí, automatický běh). Projity všechny Facebooky, YouTube a 7 Instagramů. `content/owebu.html`: streetpeopleofpecky (IG) 1 193→1 195 sledujících, Hostinec „U Stříkačky“ nové datum příspěvku 11. 11. 2026; ostatní účty beze změny (počty ZUŠ, Tenis a ZŠ už byly zapsané z předchozího průchodu). YouTube: poslední video v playlistu ZM beze změny (4. 11.), zhlédnutí ZM beze změny (9 954). Wok Pečky: datum příspěvku nelze přečíst (bez `creation_time`), ponecháno. U streetpeopleofpecky druhý údaj `<time>` na dlaždici dával 27. 8., ponecháno. `README.md`: řádek O webu ve „Stav sekcí“.

11. listopadu 2026 (O webu, druhý průchod sociálních sítí, ručně vyvolaný). Opakovaná kontrola všech účtů několik hodin po ranním běhu: `content/owebu.html` — Základní umělecká škola 473→474, Tenis Spartak 240→241, ZŠ Pečky 226→227 sledujících; ostatní účty (Facebook, 6× Instagram, YouTube) beze změny počtu i data. `content/youtube.html`, `jednani/youtube.html`: zhlédnutí záznamů ZM 9 953→9 954. Hledání akcí pro Kalendář se v tomto běhu nedělalo (od teď samostatný postup `kalendar/automation-nove-akce.md`, skill `DoPecek-nove-akce-check`, a naplánovaný úkol `pecky-online-nove-akce-denne`). `README.md`: řádek O webu ve „Stav sekcí“.

11. listopadu 2026 (Na oběd, automatický běh). `naobed/data/u-marka-pecky/2026-11.json` a `naobed/data/sinorita-pecky/2026-11.json`: přidán přepis lístku na 11. 11. 2026; `naobed/menu.json`: aktualizováno `date`/`checked` (U Stříkačky jen `checked`, nejnovější lístek je z 10. 11.; hlavní stránka profilu se nenačetla, oznámení nelze ověřit); školní jídelna už měla dnešní jídelníček; `README.md`: řádek „Na oběd“ ve „Stav sekcí“.

11. listopadu 2026 (O webu, kontrola sociálních sítí, automatický běh). `content/owebu.html`: aktualizovány počty a data u 17 účtů — změna počtu: U Marka 1,3→1,4 tis., Pravoslavná obec 355→361 členů, Pramínek FB 924→925, Siňorita 617→618, nejen kavárna u Radu (IG) 518→520, Hospoda na hřišti (IG) 271→270, Tenis Spartak 239→240, ZŠ Pečky 223→226, YouTube města 104→105, skupina Lidé pro Pečky 57→58 členů; nová aktivita 10.–11. 11. u Města Pečky, Máme rádi Pečky, Zabijačkových specialit, PEČKY město v Polabí, Vzdělávacího centra, Siňority, Hostince U Stříkačky, Tenisu Spartak a ZŠ Pečky. Beze změny počtu: ostatní účty. Wok Pečky: datum příspěvku se nepodařilo přečíst, ponecháno. YouTube: poslední video v playlistu ZM beze změny (4. 11. 2026). `jednani/update-youtube.py` + `scripts/build.py`: zhlédnutí záznamů ZM 34 záznamů, celkem 9 953 (nejvíc ZM 6/2026, 977). Kalendář: události na Facebooku (Pramínek 15. 11., knihovna Bookstart 19. 11.) už v `akce.json` jsou; nové akce nenalezeny; záložka Fotky u účtů v tomto běhu nebyla procházena. `README.md`: řádek O webu ve „Stav sekcí“.

10. listopadu 2026 (Lidé, změna složení po ustavujícím ZM 8/2026). `lide/affiliations.json`: 42 funkcí z období 2022–2026 ukončeno k 4. 11. 2026 a 42 nových vazeb od téhož dne (mandáty 21 zastupitelů, starosta, 1. a 2. místostarosta, 4 radní, předsedové a členové finančního a kontrolního výboru) podle UZ-58 až UZ-80-8/26. `lide/people.json`: štítky `byvaly-zastupitel` u 9 skončivších, štítky a životopisy u Paluskyho, Fejfara, Jedličky, Trčkové, Zedníka, Vosecké a Švejnohové. `lide/sources.json`: zápis ZM 8/2026 a 25 usnesení. `content/lide.html`: hranice období pro docházku. `lide/README.md`: kapitola „Změna složení 4. 11. 2026“ a tabulka historie vedení. Validátor čistý (21/21 zastupitelů, 7/7 rada). `README.md`: řádek Lidé ve „Stav sekcí“.

10. listopadu 2026 (Jednání, kontrola usneseni.cz). `jednani/pecky-jednani.json`: u ustavujícího zasedání ZM 8/2026 (4. 11. 2026) doplněn zápis, 17 bodů programu (předkladatel, délka, důvodová zpráva), 35 usnesení UZ-51-8/26 až UZ-85-8/26 s odkazy na detail a jmenovitým hlasováním, prezence 21 z 21, délka jednání 1 h 21 min; pole `time` odstraněno; počty v `meta` přepočítány (2 865 usnesení). RM 40/2026 (9. 11. 2026) má na usneseni.cz pořád jen pozvánku. `jednani/archive/`: ZM 8/2026 přepsáno plným zápisem a usneseními (text pozvánky zachován, web už PDF nevydává). `jednani/scripts/doplnit-jmenovite-hlasovani.py`: spojení jména „Mgr. Petr Zavřel, LL.M.“ rozděleného parserem. `jednani/scripts/absence.py` a `jednani/absence.json`: ZM 8/2026 patří do nového období 2026–2030, hranice období 2022–2026 posunuta na 4. 11. 2026 (stránka Docházka zatím zobrazuje jen 2022–2026). `jednani/shrnuti/2026-11-04-zastupitelstvo.md` přepsáno podle zápisu, nově `2026-11-09-rada.md` (jen z programu). Kalendář (`update-kalendar.py`) a Google synchronizace proběhly, Pozemky (`update-pozemky.py`) a Prostory (`update-prostory.py`) přegenerovány bez nového obsahu. Úřední deska: zápis z ustavujícího zasedání vyvěšen 10. 11. 2026, záměr pronájmu části ochozu vodárenské věže vyvěšen 10. 11. 2026 do 26. 11. 2026 (odpovídá bodu 4 RM 40/2026). Tělocvična: ve ZM 8 ani v programu RM 40 žádný související bod. `README.md`: řádky Jednání, Prostory a Tělocvična ve „Stav sekcí“.

10. listopadu 2026 (sociální sítě, automatická kontrola). `content/owebu.html`: projito 55 z 55 odkazů (Facebook, Instagram, YouTube; 56. je web fitpecky.inrs.cz bez sociální sítě); aktualizováno 14 účtů – počty: FB skupina Pravoslavná obec +6 členů (349 → 355), ZŠ Pečky FB +8 (215 → 223), ZŠ Pečky při ZŠ, MŠ a PŠ Kolín +3 (143 → 146), Instagram Hospoda na hřišti +1 (270 → 271); data posledních příspěvků: Máme rádi Pečky, Zabijačkové speciality, Město Pečky, PEČKY město v Polabí, Okrašlovací spolek, Siňorita, Knihovna, Hospoda na hřišti, ZŠ Pečky a ZŠ Kolín (všechny 9. 11.), U Marka a Pramínek FB (10. 11.), streetpeopleofpecky (27. 8.). Bez čitelného data zůstal Wok Pečky (nenalezeno), YouTube kanál (datum posledního videa nepřečteno, počet 104 beze změny). `content/youtube.html`: obnoveno zhlédnutí záznamů ZM, 9 950 u 34 záznamů (+4), nejvíc ZM 6/2026 (976); `scripts/build.py`: lastmod stránky youtube na 10. 11. 2026. `README.md`: řádky O webu a Jednání ve „Stav sekcí“. Hledání akcí pro Kalendář proběhlo dodatečně v druhém kroku téhož dne, viz další odstavec.

10. listopadu 2026 (Kalendář, akce ze sociálních sítí). Projito 53 účtů: u Facebooku Události (kde existují) a příspěvky, u 11 účtů i záložka Fotky (Město Pečky, Kulturní středisko, NAŠE PEČKY, Švejnohová, U Marka, Siňorita, Vzdělávací centrum, Pečecké služby, SŽM; fotky okrašlovacího spolku se nepodařilo otevřít, adresa přesměrovala na jiný profil), u Instagramu mřížky všech 8 účtů; pecky.cz/default/events porovnán s `akce.json` (6 položek, chybělo Bookstart 19. 11.). `kalendar/akce.json`: přidáno 6 záznamů (Bookstart – děti do 3 let 19. 11. s dokladem z pecky.cz, potravinová sbírka v Tescu Pečky 14. 11., Silvestr v naší hospodě 31. 12. z plakátu na Instagramu, výstava Sinamon Art 2. 11. – 23. 12., uzavření knihovny 16. 11., sbírka Remobil do 13. 11.); `update-kalendar.py` zapsal 6 událostí i do Google Kalendáře. Mezery: u Facebooku Fotky se nečetly u zbylých účtů a u Wok Pečky. Odstávka elektřiny 19. 11. v čp. 1042 (příspěvek Města) se nezapisovala; festival amatérských divadel 14. 11. je sdílený příspěvek z Kouřimi, ne akce v Pečkách. Změny provozu: žádné nalezeny (Pečecké služby bez nového oznámení k listopadu).

10. listopadu 2026 (Na oběd, automatická kontrola). `naobed/data/u-marka-pecky/2026-11.json` a `naobed/data/sinorita-pecky/2026-11.json`: přidán lístek na 10. 11. 2026; `naobed/menu.json`: U Stříkačky bez nového menu (nejnovější lístek 9. 11., dnešní oznámení nenalezeno), jen `checked`. Školní jídelna už měla dnešní jídelníček.

9. listopadu 2026 (ručně vyvolaná kontrola Facebooku ZŠ Pečky). `kalendar/akce.json`: přidána akce „Ředitelské volno“ 16. 11. 2026 (doklad: příspěvek ZŠ Pečky z 9. 11. 2026; volno navazuje na víkend a státní svátek 17. 11., žáci se vrátí 18. 11.); generátor `update-kalendar.py` událost zapsal i do Google Kalendáře. `naobed/menu.json`: u školní jídelny přidáno oznámení (`notice`) k 16. 11. 2026, které karta na Na oběd zobrazí v ten den. Ostatní příspěvky školy (sběr papíru, nábor psychologa a sociálního pedagoga) bez vlivu na Kalendář.

9. listopadu 2026 (Sociální sítě, automatická kontrola). `content/owebu.html`: projito 55 odkazů (Facebook, Instagram, YouTube; fitpecky.inrs.cz je web bez sledujících). Počty: Spolek železničních modelářů 4,2 → 4,3 tis., Pravoslavná obec Dobřichov-Pečky 345 → 349 členů, Pramínek FB +1 (924), Pečecké služby +1 (820), AFK Pečky FB +1 (658). Nová aktivita (datum posledního příspěvku): skupina Máme rádi Pečky 8. 11., Zabijačkové speciality 8. 11., SŽM 8. 11., U Marka 9. 11., Pravoslavná obec 8. 11., Švejnohová 8. 11., Pramínek 8. 11., AFK FB 8. 11., profil 61552053562486 9. 11., AFK Instagram 8. 11. Dlouhodobě neaktivní: Western Saloon FB (12/2024), Samer Kebab (5/2025), Spolek rodičů (2/2026), Hasiči JPO II (5/2026), FitPecky.cz (7/2026), Instagram Western Saloon (8/2026) a Nejen kavárna u Úřadu (7/2026). `content/youtube.html` (`jednani/update-youtube.py`): 9 946 zhlédnutí u 34 záznamů (+9 oproti 9 937); `scripts/build.py`: lastmod stránky youtube. Instagram datum čteno z kódů příspěvků v mřížce (peckynext: 28. 10. místo dříve zapsaného 4. 11. — ponecháno, neověřeno). Záložky Fotky/Události a plakáty pro Kalendář tentokrát neprojity (viz shrnutí běhu).

9. listopadu 2026 (Na oběd, opakovaný automatický běh). `naobed/data/u-marka-pecky/2026-11.json` a `naobed/data/hostinec-u-strikacky-pecky/2026-11.json`: přidáno menu z 9. 11. 2026 (přepis z lístků na Facebooku). Siňorita: nejnovější lístek je z 6. 11., bez nového menu, `checked` nastaveno. Školní jídelna už měla 9. 11. v archivu. `naobed/menu.json` a `/naobed/` přegenerovány buildem.

8. listopadu 2026 (Usnesení, ruční úprava). Stránka `/usneseni/` zveřejněna: přesunuta z `EXTRA_PAGES` do `MANIFEST` a `README_TO_SLUG` v `scripts/build.py` (bez noindex, v sitemapě), přidána do hlavního menu za Jednání a do `README.md` → „Stav sekcí“. Výpis seskupen podle jednání s nadpisem „datum | Rada/Zastupitelstvo města N/RRRR“; filtr orgánu a výsledku nahrazen zaškrtávátky „Skrýt nedůležité“ (schválení programu a ověřovatelů) a „Skrýt nepřijaté“; graf hlasování odstraněn; rozbalená karta má nadpis z úvodu věty usnesení a sdílený blok hlasování (`jVotesBlockHtml()` v `assets/helpers.js`, platí i v Jednání) se zdrojem a ikonou sdílení; nová podstránka `/usneseni/insta.html` (obrázek usnesení pro sociální sítě, noindex). Menu: nová sekce „Téma“ (Obchvat, Tělocvična, Voda, Volby), „Více...“ až nakonec. Insta stránky: odstraněn zbytečný svislý scroll.

8. listopadu 2026 (Lidé, ruční úprava). Z hromadné fotografie zastupitelů 2026–2030 na Facebooku města (https://www.facebook.com/mestopecky/posts/pfbid0EmsAQz2mBFzEZrqEqgVB3284VZWDuHvaran5dMzTbf72jYYDSqi9AA5AwVUdkLtel) vyříznuty a uloženy portréty `lide/foto/metelak.jpg` a `lide/foto/riha.jpg`; `lide/people.json` doplněn o `photos` u osob `metelakl` (Lubomír Metelák) a `rihad` (Dušan Říha, zvolen za Pečky srdcem; ne `rihadd`, kandidát SNK). `lide/README.md` → Fotky: výčet výjimek mimo volební složky rozšířen. Řádek Lidé ve „Stavu sekcí“ přepsán.

8. listopadu 2026 (kontrola sociálních sítí, automatický běh). `content/owebu.html`: načteny počty a data posledních příspěvků u Facebooku (stránky i skupiny), Instagramu a YouTube; změny počtů: Pravoslavná obec Dobřichov-Pečky 335→345 členů, NAŠE PEČKY (skupina) 544→546, Pramínek FB 922→923, Hostinec U Stříkačky 526→527, Volejbal 363→364, Spolek rodičů ZŠ 256→257, Pečky Pečákům 256→257, ZŠ Pečky při ZŠ, MŠ a PŠ 142→143, Pečky srdcem 130→131, YouTube Město Pečky 102→104, Instagram Pramínek 61→62, streetpeopleofpecky 1 194→1 193; nová aktivita: AFK Pečky (IG) 6. 11., Máme rádi Pečky 7. 11., U Marka 7. 11., PEČKY město v Polabí 8. 11., Švejnohová 7. 11. a další. Účet Asia&Wok (bez čitelného data) a FitPečky rezervační systém beze změny. `content/youtube.html` a `scripts/build.py` (lastmod): zhlédnutí záznamů ZM 9 937 (+4). Hledání akcí pro Kalendář doplněno dodatečně: záložka Události projita u 45 z 47 Facebook účtů (kromě Western Saloon a Samer Kebab); nadcházející akce (Pramínek kavárna Klárka 8. a 15. 11., výstava modelářů 7.–8. 11., okrašlovací spolek 10. a 24. 11.) už v Kalendáři jsou, nové nenalezeny. Záložky Fotky ani obsah Instagramů se neprošly.

7. listopadu 2026 (Jednání: opakovaná kontrola večer, ruční běh). usneseni.cz (stav k 7. 11. 2026 22:18): Rada 40/2026 (9. 11.) i Zastupitelstvo 8/2026 (4. 11.) dál jen s Pozvánkou, zápis ani usnesení nepřibyly, ostatní jednání beze změny — `jednani/pecky-jednani.json`, archiv, `kalendar/*`, `absence.json`, Pozemky, Prostory, Tělocvična zkontrolovány, beze změny (program obou jednání už byl projitý ranním během; v Radě 40 jen záměr pronájmu ochozu vodárenské věže, už v Prostorech `na_programu`, a pozemek AlzaBox). Úřední deska pecky.cz (první strana): nová pozvánka ani zápis k jednání nepřibyly, rozpor s usneseni.cz není. Shrnutí nevytvořena (není nové jednání se zápisem). Nic dalšího se nezměnilo.

7. listopadu 2026 (plakát z e-mailu + příspěvek na Facebooku, schváleno uživatelem). Kalendář: do `kalendar/akce.json` přidána akce Zabijačkové hody (8. 11. 2026, 9:00–12:00, proluka u lékárny, pořadatel mimo rejstřík → `organizer_name`; doklad: příspěvek stránky Zabijačkové a uzenářské speciality z 6. 11., plakát z e-mailu je shodný); `update-kalendar.py` založil událost i v Google kalendáři, build prošel. `sources.json`: nový zdroj `facebook-zabijackove-uzenarske-speciality`; `content/owebu.html`: odkaz v Sociálních sítích (4,5 tis. sledujících). Kalendář města pecky.cz/default/events tentokrát nezkontrolován; havárie vody z 30. 10. (e-mail z uradvmobilu.cz) do kalendáře nezapsána.

7. listopadu 2026 (týdenní kontrola zdrojů, automatický běh). `jednani/pecky-jednani.json` a `jednani/archive/` (+ `index.json`): nově Rada 40/2026 (9. 11. 2026, 15:00, obřadní síň) z pozvánky (11 bodů), zatím bez zápisu; ZM 8/2026 (4. 11.) dál jen s pozvánkou, YouTube odkaz už má. `prostory/prostory.json`: u části ochozu vodárenské věže `na_programu` (RM 40/2026, bod 4, záměr pronájmu); `python3 prostory/update-prostory.py`. Bod 5 (záměr pronájmu části pozemku 47/2 ve Velkých Chvalovicích, AlzaBox) je pozemek, ne prostor — nezapsáno. `kalendar/*`: přegenerováno (nová událost Rada 40/2026, Google synchronizace proběhla). `jednani/absence.json`, Pozemky: přepočteno bez změny obsahu. Úřední deska: `o-webu/uredni-deska-monitoring/2026.txt` +3 dokumenty (výběrová řízení z 6. 11.), `prilohy-2026.txt` +6 příloh, `summary.py`, README monitoringu (1 932 záznamů). `jednani/update-youtube.py`: 9 933 zhlédnutí (+88), `scripts/build.py` lastmod. Zkontrolováno, beze změny: komise, výbory, školská rada (žádný nový zápis), Pečecké noviny (poslední 11/2026), Zakázky (193 výsledků, 0 nových ID), Smlouvy (156 / 49), Aktuality města (akce už v Kalendáři, nic o stavbě tělocvičny), Aktuality Pečeckých služeb (nejnovější 21. 10. 2026), Monitoring Facebooku (všechny uzavřené měsíce stažené). Přeskočeno: kontrola 52 účtů sociálních sítí (poslední 6. 11. 2026). Shrnutí Rady 40/2026 nevytvořeno — zápis ještě není.

7. listopadu 2026 (Na oběd, automatický běh). `naobed/data/u-marka-pecky/2026-11.json` a `naobed/menu.json`: doplněn lístek U Marka ze soboty 7. 11. 2026 (polévka, 14 jídel, šopský salát, omáčky, obal). Siňorita a U Stříkačky bez nového menu (nejnovější lístky z 6. 11.), pouze `checked`. `naobed/data/skolni-jidelna-pecky/2026-11.json`: přibyl jídelníček na 9.–13. 11. 2026. `README.md`: přepsán řádek „Na oběd“.

6. listopadu 2026 (Na oběd, odpolední běh). `naobed/data/hostinec-u-strikacky-pecky/2026-11.json` a `naobed/menu.json`: doplněno menu U Stříkačky na pátek 6. 11. (U Marka a Siňorita i školní jídelna už dnešek měly, přeskočeno). `README.md`: řádek „Na oběd“ ve Stavu sekcí.

6. listopadu 2026 (kontrola sociálních sítí). Projito 52 účtů (43 Facebook, 8 Instagram, 1 YouTube). `content/owebu.html`: změněné počty u 7 účtů (FB skupina Pravoslavná obec 330→335, Pečky srdcem 128→130, Pramínek FB +1, FB skupina NAŠE PEČKY – komunita +1, Pečecké služby +1, VZC −1, streetpeopleofpecky −1) a nová aktivita u 12 účtů (Město Pečky 5. 11., PEČKY město v Polabí 6. 11., U Marka 6. 11., AFK FB 6. 11., KS, Pramínek FB, Pečecké služby, Siňorita, U Stříkačky, Volejbal, ODS, ZŠ Kolín 5. 11.); snímek k 6. 11. `content/youtube.html` + `scripts/build.py` (lastmod): zhlédnutí záznamů ZM 9 845 (+77). Kalendář: hledání akcí na plakátech/ve Fotkách se v tomto běhu neprovedlo (mezera).

6. listopadu 2026 (Aktuality města: kontrola). Prošly se všechny 3 strany Aktualit města (14 položek). `kalendar/akce.json`: Degustace moldavských vín (13. 11.) dostala jako `evidence[0]` aktualitu pecky.cz z 5. 11. a podle ní opravený čas (20:00–23:00 místo 19:00), místo (malý sál KD), název, popis a poznámku o rozporu s programem KD; ostatní akce (Koncert sv. Cecílie, Vánoční jarmark MŠ Mašinka, přednášky KD, kurz jógy, Rong string) už v kalendáři byly s dokladem z pecky.cz. Kalendář znovu vygenerován a synchronizován s Google. `content/telocvicna.html`: beze změny (zmínka o zastavení stavby v Aktualitách není). Odstávky vody (30. 10., 2. 11.), odstávka elektřiny 19. 11., uzavírky II/329 a ul. K. Havlíčka Borovského web nevede nebo už jsou zapsané. `README.md`: Stav sekcí Kalendář a Tělocvična. Nově: stránka `/kalendar/posledni-pridane.html` (nelinkovaná), pole `added` v `akce.json`, generuje `update-kalendar.py`.

6. listopadu 2026 (Na oběd: druhý běh dne). `naobed/data/u-marka-pecky/2026-11.json` a `naobed/menu.json`: doplněn lístek U Marka z 6. 11. 2026 (2 polévky, 13 jídel, šopský salát, omáčky), na ranní kontrole ještě nebyl. U Stříkačky stále bez menu na 6. 11. (poslední lístek z 5. 11.), pouze `checked`. Siňorita a školní jídelna už měly dnešní menu. `README.md`: přepsán řádek „Na oběd“.

6. listopadu 2026 (Na oběd: denní menu). `naobed/data/sinorita-pecky/2026-11.json` a `naobed/menu.json`: doplněn lístek Siňority z 6. 11. 2026 (2 polévky, menu, 4 jídla, 2 saláty). U Marka a Hostinec U Stříkačky bez nového menu (nejnovější lístky z 5. 11.), pouze `checked`. Školní jídelna už měla dnešní jídelníček. `README.md`: přepsán řádek „Na oběd“.

5. listopadu 2026 (barvy hlaviček v Jednání). Hlavičky řádků Rady jsou bordó a Zastupitelstva modré s bílým textem, stejně jako bannery na Domů (`jRowTypeClass()` v `content/jednani.html`, styl v `assets/styles.css`). Výbory, komise a školská rada mají hlavičku v šedé rámečku. Rozbalené jednání má 3px rámeček v barvě hlavičky a hlavičku na třech řádcích (název ve velikosti h3, datum, délka schůze); délka schůze je vidět jen v rozbaleném stavu; avatary v hlavičce mají 24 px (sbaleno) a 40 px (rozbaleno); detail jednání má padding 14 px; avatary účastníků jsou v hlavičce u všech typů jednání (dřív u Zastupitelstva v detailu) a velké avatary (40 px) v rozbaleném stavu jsou jen na desktopu; avatary v hlavičce se překrývají.

5. listopadu 2026 (vzhled usnesení v Jednání). Text usnesení v rozbaleném bodu je bez levého okraje a tučně má rozhodnutí na začátku a peněžní částky (`jResTextHtml()` v `content/jednani.html`, styl v `assets/styles.css`). Zamítnutý návrh a přijatá usnesení jsou v jednom `agenda-res-list`. Důvodová zpráva bodu je bez levého okraje a pozadí, větším písmem a zarovnaná s názvem bodu, blok usnesení pod ní začíná ve stejném místě.

5. listopadu 2026 (úprava zobrazení Jednání). Zamítnutý návrh usnesení (`rejected_vote`) už ve sbaleném bodu programu nezobrazuje štítek „Zamítnuto“ a počty hlasů; stav ukazuje jen kroužek za názvem a podrobnosti jsou v rozbaleném bodu, stejně jako u přijatých usnesení (`jRenderRejectedVote` v `content/jednani.html`, popis v `jednani/README.md`).

5. listopadu 2026 (Na oběd: druhý opakovaný běh). `naobed/data/hostinec-u-strikacky-pecky/2026-11.json` a `naobed/menu.json`: doplněn lístek Hostince U Stříkačky z 5. 11. 2026 (vývar s nudlemi, 8 jídel, přílohy a omáčky; telefon pro objednávky v poznámce). U Marka, Siňorita i školní jídelna už měly dnešní menu (přeskočeno). `README.md`: přepsán řádek „Na oběd“.

5. listopadu 2026 (Na oběd: opakovaný automatický běh). `naobed/data/hostinec-u-strikacky-pecky/2026-11.json` a `naobed/menu.json`: doplněn lístek Hostince U Stříkačky ze 4. 11. 2026 (gulášová, 7 jídel; řádek s omáčkami na náhledu oříznutý, vynecháno); na 5. 11. lístek zatím není. U Marka a Siňorita už měly dnešní menu, školní jídelna dnešní jídelníček. `README.md`: přepsán řádek „Na oběd“.

5. listopadu 2026 (O webu: kontrola sociálních sítí, automatický běh). `content/owebu.html`: projito 52 účtů (54 řádků; Asia&Wok a Western Saloon na FB jsou v seznamu dvakrát). Počet sledujících se změnil u 5 účtů: FB skupina Pravoslavná obec 328 → 330 členů, Hasiči Pečky JPO II 950 → 951, FB skupina NAŠE PEČKY – komunita 540 → 543 členů, TJ Sokol 236 → 237, YouTube 100 → 102 odběratelů. Nová aktivita u 16 účtů (Máme rádi Pečky, Město Pečky, U Marka 5. 11., NAŠE PEČKY FB i IG, Alena Švejnohová, Pramínek FB i IG, Vzdělávací centrum, U Stříkačky, Pečky NEXT FB i IG, TJ Sokol, ZŠ Pečky při ZŠ Kolín, Pečky srdcem, YouTube – ZM 8/2026); ostatní beze změny data. Datum na Instagramu se čte dekódováním času ze zkráceného kódu příspěvku (`/p/<kód>/`; ověřeno proti AFK Pečky, 31. 10.), protože `<time>` ani HTML detailu datum nenese. `content/youtube.html` (`jednani/update-youtube.py`): 9 768 zhlédnutí u 34 záznamů (dřív 9 642, +126), ZM 8/2026 má 554, největší nárůst ZM 8/2026 (+107) a ZM 7/2026 (+9); `scripts/build.py`: `lastmod` stránky youtube na 5. 11. 2026. Nové akce pro Kalendář: žádné nalezeny (události čteny u 34 facebookových stránek, bez skupin, Instagramu a několika podniků (Western Saloon, Samer Kebab, Asia&Wok, Vinotéka, Hospůdka); nadcházející jen Hanky Panky 6. 11., výstava modelářů 7.–8. 11. a Komunitní kavárna 8. a 15. 11., všechno už v kalendáři; fotky otevřeny jen u Města Pečky a Kulturního střediska, bez nového plakátu). Změny provozu: žádné nalezeny.

5. listopadu 2026 (Na oběd: denní menu). `naobed/data/u-marka-pecky/2026-11.json` a `naobed/data/sinorita-pecky/2026-11.json`: doplněn lístek z 5. 11. 2026 (U Marka: 2 polévky, 14 jídel; Siňorita: 2 polévky, menu, 5 jídel, 2 saláty). U Stříkačky bez nového menu (poslední lístek 4. 11., příspěvky na Facebooku se nenačetly), pouze `checked`. Školní jídelna už měla dnešní jídelníček (přeskočeno). `naobed/menu.json` a `/naobed/` přegenerovány.

4. listopadu 2026 (Jednání: ZM 8/2026 jako ustavující). `jednani/volebni-obdobi.json`: přidána hranice „Ustavující zasedání 2026“ (zdroj: pozvánka na úřední desce) → ve výpisu Jednání nad ZM 8/2026 dělicí čára; `content/jednani.html` (`jTermDividerHtml`) ji vyznačí i u prvního řádku skupiny, je-li to přímo ustavující zasedání. `jednani/update-youtube.py`: ustavující zasedání 4. 11. 2026 je v grafu zlatě a v legendě; `jednani/youtube.html` přegenerováno.

4. listopadu 2026 (Jednání: kontrola usneseni.cz, večer). Na usneseni.cz nic nového (ZM 8/2026 má stále jen Pozvánku, RM 39/2026 poslední zápis); archiv `jednani/archive/` je kompletní. `jednani/pecky-jednani.json`: u ZM 8/2026 doplněn `links.youtube` (záznam už je v playlistu „Zasedání ZM“, shodný s dřívějším odkazem na živý přenos, 1:20:49; bez kapitol, takže zatím bez `video_ts`). Úřední deska souhlasí (pozvánka na ZM 4. 11. 2026 v 16:30 v KD s odkazem na YouTube). Absence, Kalendář, Prostory, Tělocvična: zkontrolováno, beze změny.

4. listopadu 2026 (Monitoring úřední desky: hledání). Nad výpisem na `/o-webu/uredni-deska-monitoring/` přibylo pole pro hledání v názvech dokumentů (generuje `o-webu/uredni-deska-monitoring/summary.py`): bez ohledu na diakritiku, více slov = všechna musí sedět, kombinuje se s filtrem témat, strom měsíců ukazuje jen měsíce s nálezem, pod polem je počet nalezených. Text příloh se nehledá (jen lokální index). Popis v `o-webu/uredni-deska-monitoring/README.md` → „Hledání na stránce“.

4. listopadu 2026 (Pečecké noviny: obrázek pro sociální sítě). Nová nástrojová stránka `/noviny/insta.html` (`content/noviny-insta.html`, záznam `noviny-insta` v `EXTRA_PAGES` a `BEZ_RAMCE` ve `scripts/build.py`): bez hlavičky a patičky, noindex, mimo sitemapu, Uložit/Sdílet jako PNG 1:1, 4:5, 3:4. Obsah je zelený banner z Domů (`_dash_noviny()` přes `{{NOVINY_INSTA}}`). Odkaz sdílecí ikonou vedle nadpisu „Poslední číslo“ v `content/zpravodaj.html` (styl `.noviny-latest .meeting-share` v `assets/styles.css`). Dokumentace: `noviny/README.md` (sekce Obrázek pro sociální sítě), řádek v `CLAUDE.md`, „Stav sekcí“ v `README.md`.

4. listopadu 2026 (doplnění archivu jednání). Velký archiv `jednani/archive/` končil u jednání z 4. 8. 2026; doplněno 16 jednání (Rada 28–39/2026, Zastupitelstvo 5, 6, 7 a 8/2026 — to jen s Pozvánkou, zápis zatím není) včetně zápisů, usnesení s detaily (ZM s hlasováním po jménech), a u 11 z nich textu Pozvánky; u zbylých web Pozvánku nevydává. Nové skripty `jednani/scripts/archive-capture.js` (sběr v Chrome do souboru), `archive_capture_import.py` (sestavení záznamu a `index.json`) a `archive_parse.py` (parser zápisu s testem). Kontrola proti `pecky-jednani.json`: čísla a hlasy všech usnesení sedí u všech 16 jednání, počty bodů programu a přítomných také (výjimky: Rada 33/2026 — archiv má 12 bodů, `pecky-jednani.json` 9; ZM 8/2026 — v archivu bez bodů, protože zápis neexistuje). Do `jednani/automation-kontrola-usneseni-cz.md` přibyl krok 5b: při každé kontrole ukládat jednání do archivu; upraven krok 8g (jména hlasování se berou z archivu) a `jednani/README.md`.

4. listopadu 2026 (rozšíření stránky Pečecké noviny vs. DoPeček.cz o 5 starších článků, na pokyn uživatele). Přidány články o 1., 3., 4., 5. a 6. zasedání zastupitelstva 2025 (Pečecké noviny 3/2025 s. 4, 7–8/2025 s. 4, 10/2025 s. 4, 12/2025 s. 4, 1/2026 s. 4) do `noviny/zastupitelstvo.json` a výřezy do `noviny/zastupitelstvo/`; v 1/2026 přebarven sousední nadpis Blahopřání. Článek o 2. zasedání 2025 (2. 4. 2025) v novinách nalezen nebyl.

4. listopadu 2026 (nová podstránka Pečeckých novin, na pokyn uživatele). **Pečecké noviny:** přibyla stránka `/noviny/zastupitelstvo.html` (nadpis „Pečecké noviny vs. DoPeček.cz“, perex vysvětluje srovnání článku z novin s automatickým shrnutím: míra detailu a výběr témat) — pro každé zasedání zastupitelstva 2026 (1., 2., 4., 5., 6., 7.) nadpis s číslem novin a stranou, výřez článku z PDF vlevo a widget „Ze zastupitelstva“ (jako na Domů) vpravo. Nové soubory: `content/zastupitelstvo.html`, `noviny/zastupitelstvo.json` (seznam článků a výřezů), `noviny/zastupitelstvo.py` (renderování výřezů do `noviny/zastupitelstvo/`), funkce `render_noviny_zastupitelstvo()` a záznam v `EXTRA_PAGES` ve `scripts/build.py`, styly `.nzm-*` v `assets/styles.css`; odkaz ze „Související“ na `/noviny/`, řádek v tabulce `CLAUDE.md`, sekce v `noviny/README.md`. Článek o 3. zasedání (25. 5. 2026) v číslech 5/2026 a 6/2026 nalezen nebyl.

4. listopadu 2026 (opakovaná kontrola Pečeckých novin). Archivní rozcestník pecky.cz vrací 403 (bot ochrana), vyhledávání nic nového nenašlo; poslední vydání zůstává 11/2026 (208 vydání, zapsáno dříve téhož dne). Další číslo 12/2026 se čeká na začátku prosince. Zkontrolováno, beze změny.

4. listopadu 2026 (jmenovité hlasování zastupitelstva). Do `jednani/pecky-jednani.json` doplněno pole `vote_names` (pro / proti / zdrželi se / nehlasovali) u všech 433 usnesení Zastupitelstva 2021–2026: 415 skriptem `jednani/scripts/doplnit-jmenovite-hlasovani.py` z archivu, 18 usnesení ZM 5/2026, 6/2026 a 7/2026 ručně ze zápisů na usneseni.cz. Web je ukazuje v rozbaleném bodu jako „Jak hlasovali“ (`content/jednani.html`, `assets/styles.css`); Rada jména nemá (zdroj uvádí jen počty). Postup pro nová jednání: krok 8g v `automation-kontrola-usneseni-cz.md`, popis v `jednani/README.md`.

4. listopadu 2026 (úpravy po kontrole, na pokyn uživatele). **Smlouvy:** souhrn skupiny přepsán podle Hlídače státu na 156 smluv / 97 027 982 Kč (dřív 185 / 104 558 592 Kč); úřad beze změny. **Kalendář:** zapsán florbal TJ Sokol Pečky (inzerce v Pečeckých novinách 11/2026, s. 14): čtvrtky 16:00 (mladší) a 17:00 (starší), Sokolovna, od 5. 11. do 17. 12. 2026 (14 termínů), všechny s poznámkou „Negarantováno“ — inzerce neuvádí začátek ani konec; u starší skupiny poznámka o překryvu s badmintonem dospělých z rozvrhu Sokolovny.

4. listopadu 2026 (týdenní kontrola /DoPecek-update, doplnění po kontrole Jednání). **Pečecké noviny:** doplněno vydání 11/2026 (Listopad 2026, 16 stran, vyšlo 2. 11. 2026): `noviny/Data/PN 2026/2026-11.pdf`, fulltext a záznam v `noviny/pecky-noviny.json` (208 vydání, 3 192 stran), obálka `noviny/img/2026-11.jpg`, náhledy stran `noviny/pages/2026-11/`, karta „Poslední číslo“ v `content/zpravodaj.html` (Říjen přesunut do roku 2026); tiráž (redakce Alena Brantová, rada Zavřel, Kusá, Hartman) beze změny. Plakáty z novin: str. 12 Adventní setkání v Pečkách (29. 11.) a str. 15 Rozsvícení stromu ve Velkých Chvalovicích (28. 11.) — obě akce už v kalendáři, v `kalendar/akce.json` doplněn doklad z novin a poznámka s programem; str. 14 inzerce Sokol Pečky, oddíl florbalu (čtvrtek 16–17 a 17–18, Sokolovna) — pravidelný trénink bez data začátku, nezapsáno. **Úřední deska:** 1 nový dokument (498396, rozhodnutí o povolení stavby v k. ú. Pečky, vyvěšeno 3. 11. 2026) do `2026.txt` a příloh (`prilohy-2026.txt`, stažení a extrakce), stránka Monitoringu přegenerována (1 929 dokumentů); do jiných sekcí nic nepatří. **Kalendář:** z Aktualit města přibyla akce Koncert k poctě sv. Cecílii (19. 11. 2026 17:30, sál ZUŠ Pečky), synchronizováno do Google Kalendáře; ostatní položky Aktualit (Falklandy, jarmark MŠ Mašinka, Rong string, jóga v knihovně, Pouť do Říma, Okřídlená svatba) už v kalendáři jsou. **Tělocvična:** nový řádek z Pečeckých novin 11/2026, s. 3 (jednání se soudním znalcem v první polovině října, termín obnovení prací nelze stanovit); v Aktualitách města zmínka o zastavení stavby není. **Monitoring Facebooku města:** doplněn listopad 2026 (3 příspěvky, stav k 4. 11.). **Smlouvy:** žádná nová smlouva (nejnovější z 27. 10. už v tabulce), úřad 49 smluv / 33 899 163 Kč beze změny; skupina podle Hlídače státu hlásí 156 smluv / 97,0 mil. Kč proti 185 / 104,6 mil. Kč v tabulce — úbytek, čísla ponechána beze změny a nahlášena. **Zakázky:** beze změny (193 výsledků, 13 ID ve snímku). **Výbory, komise, školská rada:** beze změny. **Aktuality Pečeckých služeb:** Havárie, Oznámení, Odpady a vodoměry bez novinek (Voda i Kalendář aktuální).

4. listopadu 2026 (týdenní kontrola Jednání). Na usneseni.cz přibyl zápis a usnesení RM 39/2026 (2. 11. 2026): `jednani/pecky-jednani.json` doplněn o 2 usnesení (UR-338 a UR-339-39/26), délky bodů, docházku (6 ze 7), důvodové zprávy a zamítnutý návrh prodeje/zápůjčky sochy Klementa Gottwalda (0–6–0); čas `time` smazán. ZM 8/2026 (4. 11. 2026) zůstává jen s Pozvánkou, živý přenos je doplněný a sedí s úřední deskou pecky.cz. Nové shrnutí `jednani/shrnuti/2026-11-02-rada.md` (banner „Z poslední Rady města“ na Domů). Přegenerováno: Pozemky/parcely (`update-pozemky.py`), Kalendář (`update-kalendar.py`), docházka (`absence.py`). Tělocvična: nový řádek 2. 11. 2026 (schůzka se znalcem 9. 11., diagnostika piloty) v `content/telocvicna.html` + `telocvicna/HISTORIE.md`. Prostory: zkontrolováno, beze změny.

4. listopadu 2026 (denní kontrola sociálních sítí, 49 účtů). Počet sledujících: Pravoslavná obec (FB skupina) 325 → 328 členů, Alena Švejnohová 971 → 972, Pečecké služby 815 → 818, NAŠE PEČKY – komunita (FB skupina) 538 → 540 členů, Instagram AFK Pečky 361 → 362, ZŠ Pečky při ZŠ Kolín 141 → 142, ostatní beze změny. Nová aktivita: 4. 11. (PEČKY město v Polabí, U Marka, Siňorita, NAŠE PEČKY – komunita), 3. 11. (Máme rádi Pečky, Město Pečky, Školní jídelna, Pramínek FB, U Stříkačky, ZUŠ). Datum posledního příspěvku na Instagramu se četlo z kódů příspěvků (nejnovější z prvních 12 dlaždic). YouTube Město Pečky 100 odběratelů beze změny; `jednani/update-youtube.py` obnovil `content/youtube.html` (33 záznamů, 9 172 zhlédnutí, +8). Fotky ani Události nebyly tento běh procházeny, hledání akcí a změn provozu pro Kalendář se neprovedlo.

4. listopadu 2026 (denní běh Na oběd). Doplněno menu U Marka a Siňority z 4. 11. 2026 (přepis z fotografie do `naobed/data/<id>/2026-11.json` a `menu.json`). U Stříkačky bez nového menu (poslední příspěvek je lístek z 3. 11.), označeno jako zkontrolováno. Školní jídelna už měla jídelníček na dnešek; skript nepřidal žádný nový den.

3. listopadu 2026 (opakovaný běh Na oběd). U Stříkačky doplněno menu z 3. 11. 2026 (přepis z fotografie do `naobed/data/hostinec-u-strikacky-pecky/2026-11.json` a `menu.json`). U Marka, Siňorita a školní jídelna už měly dnešní menu (přeskočeno).

3. listopadu 2026 (denní kontrola sociálních sítí, 49 účtů). Počet sledujících: Pečky NEXT (Facebook) 327 → 328, ostatní beze změny. Nová aktivita 3. 11. 2026: U Marka, Pečecké služby, Alena Švejnohová, Instagram Pramínek. YouTube Město Pečky 100 odběratelů beze změny; `jednani/update-youtube.py` obnovil `content/youtube.html` (33 záznamů, 9 164 zhlédnutí). Fotky ani Události nebyly tento běh procházeny, hledání akcí pro Kalendář se neprovedlo.

3. listopadu 2026 (otevírací doba Hospůdky na hřišti ve Velkých Chvalovicích). Z plakátu „Zimní otevírací doba od 1. 11.“ (příspěvek ve Facebook skupině, 2. 11. 2026) doplněno `opening_hours` v `lide/organizations.json` (st–čt 17:00–23:00, pá–so 17:00–24:00, ne–út zavřeno), nový zdroj v `lide/sources.json`; `naobed/README.md` upraven, že doba už je známá. Build bez chyb.

3. listopadu 2026 (denní běh Na oběd). U Marka a Siňorita doplněno menu z 3. 11. 2026, U Stříkačky lístek z 2. 11. 2026 (nejnovější příspěvek; přepis z fotografií, zapsáno do `naobed/data/<id>/2026-11.json` a `menu.json`). Školní jídelna už měla dnešní jídelníček (přeskočeno). Dodatečně doplněn lístek Siňority z 2. 11. 2026 (dohledán v sekci Fotky na Facebooku).

3. listopadu 2026 (oprava času přednášek okrašlovacího spolku). Začátek přednášek 3., 10. a 24. 11. 2026 vrácen na 18:30 (platí podle aktualit města a plakátu spolku); program KD Pečky (18:00) je jen přehled, takže pravidlo „novější zdroj“ se na něj nevztahuje — upřesněno v `CLAUDE.md`, poznámky u akcí opraveny.

3. listopadu 2026 (sloučení dalších duplicit v Kalendáři). `kalendar/akce.json`: přednášky Pečeckého okrašlovacího spolku 10. 11. (Hradiště z doby bronzové) a 24. 11. 2026 (Pouť do Říma) sloučeny s obecnými záznamy z programu KD Pečky (doklad přesunut do `evidence`, druhý záznam smazán). Podle nového pravidla „aktuální údaje z novějšího zdroje“ se u všech tří přednášek včetně té ze 3. 11. (Falklandy) mění začátek z 18:30 na 18:00 (program KD z 24. 9. 2026 je novější než aktuality města z 30. 7.–1. 9. 2026); rozpor v poznámce. Pravidlo doplněno do `CLAUDE.md`. Google Kalendář synchronizován.

3. listopadu 2026 (kontrola duplicit v Kalendáři). `kalendar/scripts/update-kalendar.py`: nová funkce `najdi_podezrele_duplicity()` a výpis `POZOR možná duplicita` při každém běhu — dvojice akcí téhož pořadatele ve stejný den do 60 minut od sebe se shodným slovem v místě; kurzy a řady se společným začátkem názvu se přeskakují. Popsáno v `kalendar/README.md`.

3. listopadu 2026 (sloučení duplicity v Kalendáři). `kalendar/akce.json`: dne 3. 11. 2026 byla přednáška Pečeckého okrašlovacího spolku v Kulturním domě vedena dvakrát — „Pečecký okrašlovací spolek – přednáška“ (18:00, jen doklad z programu KD Pečky) a „Falklandy, ostrovy vzdorující času“ (18:30, doklad z pecky.cz). Podle pravidla „jedna akce = jeden záznam“ zůstal záznam s dokladem z pecky.cz (18:30), doklad z programu KD se přesunul do jeho `evidence`, do poznámky přibyla zmínka o rozdílu 18:00/18:30 a druhý záznam se smazal. Google Kalendář přes `update-kalendar.py` synchronizován (1 událost smazána).

3. listopadu 2026 (úprava Voleb 2026 a postupu kontroly sociálních sítí). V tabulce „Volební uskupení“ na Volbách 2026 (`content/volby2026.html`) odstraněny odkazy na Facebook a Instagram uskupení i počty sledujících s daty posledních příspěvků; u každého uskupení zůstal odkaz na kandidátní listinu na volby.gov.cz. Z `assets/styles.css` smazána pravidla `.socials-cell .social-meta` a šířky posledního sloupce na 50 %. V `volby/2026/README.md` zrušeny bloky „Kde se volí“, „Perex“, „Podzáložky“ a „Sociální sítě uskupení“. V `o-webu/automation-socialni-site.md` zrušen krok 4 (promítnutí na Volby 2026), upraveny `o-webu/README.md` a skilly `DoPecek-socialni-site-check` a `DoPecek-update`: kontrola sociálních sítí se týká už jen O webu.

2. listopadu 2026 (týdenní kontrola zdrojů, bez změny obsahu). Smlouvy: Hlídač státu stále 185 smluv / 104,6 mil. Kč (úřad 49 / 33,9 mil. Kč), nejnovější podpis 27. 10. 2026 už v tabulce. Zakázky: 193 výsledků jako dřív, 13 ID z první strany výpisu je ve snímku; úplná rekonciliace pole `ids` se nedělala (stránkování Hlídače vrací UUID bez ID `P##V########`). Aktuality města (3 strany): všechny akce už v Kalendáři, bez zmínky o zastavení stavby tělocvičny. Úřední deska: poslední položky z 28. 10. 2026 už v `2026.txt`. Monitoring Facebooku: říjen 2026 uzavřen 1. 11., nic nechybí. Noviny: nové vydání nevyšlo. Jednání, výbory, komise a sociální sítě zkontrolovány dříve téhož dne (viz tabulka Stav sekcí). Aktuality Pečeckých služeb (Havárie, Oznámení, Odpady, Zapisování stavů vodoměrů, včetně archivu): vše už je ve Vodě a v Kalendáři (nejnovější havárie 30. 10., oznámení 21. 10., odpady 6. 1., vodoměry 19.–30. 9. 2026). Do tabulky Stav sekcí přepsáno jen datum kontroly u Kalendáře, Tělocvičny, Smluv, Novin a Zakázek.

2. listopadu 2026 (zkrácení sloupce „Co naposledy“ ve „Stavu sekcí“). Dlouhé buňky v `README.md` zkráceny na 1–2 věty; původní plné znění zde: **O webu:** sociální sítě (druhá kontrola 2. 11. 2026, 55 odkazů): počty Pravoslavná obec 319 → 325 členů, NAŠE PEČKY – komunita 536 → 538, U Stříkačky 524 → 526, Siňorita 616 → 617, AFK FB 656 → 657, Pramínek FB 919 → 921, hasiči 949 → 950, ZŠ 214 → 215; nová aktivita u 6 účtů (Okrašlovací spolek, Pravoslavná obec, Siňorita, U Stříkačky, skupina 302811704063917, Knihovna); zhlédnutí záznamů ZM na YouTube 9 163 **Volby 2026:** promítnuty účty (kontrola 31. 10. 2026): Pečky NEXT FB 328 → 327, Pečky Pečákům 255 → 256, ODS 265 → 266, Pečky srdcem 126 → 128 (poslední příspěvek 27. → 28. 10.), skupina SPD 56 → 57 členů, ostatní beze změny (NAŠE PEČKY FB i IG, Pečky NEXT IG) **Kalendář:** Pramínek Dobřichov (plakát Listopad 2026 a Události na Facebooku): 30 nových termínů (kavárna, Švadlenka, Tvořivý listopad, Jóga, Filatelistický kroužek, Krabice od bot, Průvod podzimníčků aj.), Zálesák od 3. 11. posunut na 17:15 **Voda:** dvě nové události: havárie vodovodu na Masarykově náměstí (30. 10. 2026) a plánovaná odstávka 2. 11. 2026 (J. A. Komenského, Chvalovická, V Kaštánkách, Nymburská, areál TONA, U Měnírny, Velké Chvalovice; Aktuality města a Pečeckých služeb), 60 událostí / 72 zdrojů **Dotace od města:** nová stránka `/dotace/` (sekundární menu za Pokladnou): skládaný sloupcový graf dotací po letech 2016–2026 a příjemcích (77 smluv, 13 dodatků, 17,94 mil. Kč), blok Investiční akce Sokola 2019 (3,6 mil. Kč, smlouva č. 30/2019) a tabulka dodatků ke smlouvám (2 navýšení: AFK 2018 +20 000 Kč, Sokol 2025 +110 000 Kč) **Obchvat:** nová stránka `/obchvat/` (hlavní menu před Tělocvičnou): blok „Obchvat města“ přesunut ze stránky Plán, přidán perex a situační mapa; oddíl „Co o obchvatu říká územní plán“ (2 km, 1,71 ha, S9,5/70, napojení, limity, doprava 2010 podle výroku ÚP po změně č. 2, 04/2024), dva řádky časové osy (2010, 04/2024), oddíl „Zástavba, která s obchvatem počítá“ (lokality Z08, Z09, Z11), upřesněná věta o koridoru v územním plánu a nový zdroj; z archivu jednání (2001–2026) a Pečeckých novin (2005–2026) doplněno 10 nových řádků časové osy a rozšířeno dalších 6 (2008, 10/2008 článek o 2,13 km a 85 mil. Kč, 2014 korespondence s krajem, 2016, 2017, 2019, 9. 2021, 2022–2024, 12/2025), oprava RM 10. 1. 2022 (usnesení ukládá doprojektování protihlukové stěny, ne schválení strategie výkupu), hlasování ZM 20. 10. 2021 (12:0:6), nové oddíly „Obchvat ve volebních programech“ a „Stará silnice II/329 a přechod u hřbitova“, odkazy na jednání a noviny **Plán:** projity všechny dokumenty ze sekce „Strategický plán“ na pecky.cz (Souhrn, plné znění, Excel aktualizace 2020, 3 dodatky, Akční plán 2024–2026, Adaptační strategie, Zásady pro investory): nový výklad plnění plánu (Excel s aktualizací 2020: 197 z 339 úkolů 2016–2020 splněno, od 2021 stav chybí; původní Souhrn: 13 splněno), čísla 697 úkolů / 558,5 mil. Kč po aktualizaci 2020 vedle původních 718 / 360,8 mil. Kč, callouty Aktualizace plánu (dodatky 6/2020, 12/2020, 9/2021) a Jak se verze liší; řádky tabulky Sociální pracovník, Stacionář, Tělocvična (178 mil. Kč v Akčním plánu), Obchvat, Mlýnský náhon (2. etapa splněna 2018, 15 mil. Kč v Akčním plánu) a Veřejné WC doplněny; nová tabulka Další položky Akčního plánu 2024–2026 včetně srovnání částek původního plánu a Akčního plánu (tělocvična 140 → 178 mil. Kč, náhon 5,4 → 15 mil. Kč, kabiny 6 → 9,7 mil. Kč, městská policie, workout, cyklostezky, Benešák, WC, obchvat, vodojem); nahrazen odkaz na Adaptační strategii a Zásady pro investory shrnutím **Pozemky:** nové fulltextové vyhledávání v tabulkách Nákup/Prodej (hledaný výraz v URL `?q=`, tlačítko Kopírovat odkaz); do tabulek doplněno 133 bodů ze starších jednání 2013–3/2021 (82 jednání z úřední desky a archivu města; po sloučení rady a zastupitelstva nákup 95 a prodej 44 unikátních obchodů; odebrány součty cen pod tabulkami; katastr z textu bodu nebo kontextu zápisu; nový `extract_rows_starsi()` v `update-pozemky.py`) **Prostory:** ordinace logopedie (čp. 292): po usnesení UR-323-36/26 stav „pronajato od 30. 10. 2026“ (5 100 Kč/měsíc, při využití 2 dny v týdnu 1 020 Kč, + služby 2 000 Kč, na dobu neurčitou), banner „Na programu“ odstraněn; vinotéka v Domě služeb (čp. 184): UR-325-36/26 — smlouva ukončena dohodou k 31. 12. 2026 **Volby 2014:** nová stránka `/volby/2014/`: výsledky pěti uskupení, tabulka 21 zvolených podle osobních hlasů s funkcemi (ČSÚ, Pečecké noviny 11/2014 a 12/2014), tlačítko ročníku 2014 v rozcestníku; nadpis „Výsledky voleb“ nad kartami uskupení (2014, 2018, 2022), z rozcestníku odebrán popisek „Volby:“ **Volby 2022:** nový blok „Kolik kdo dostal hlasů od voličů?“: tabulka 21 zvolených zastupitelů podle osobních hlasů (zápis o výsledku voleb) s pořadím na kandidátce, funkcemi a legendou uskupení; zkrácený perex a texty kolem karet; chipy koalice/opozice v rohu karty, `party-body` v pravé polovině karty na velkých obrazovkách; odstraněn blok „Kdo byl zvolen“ **Pečecké noviny:** vydání 10/2026 (Říjen 2026, 16 stran) doplněno do archivu (207. vydání celkem, 3176 stran) — PDF z pecky.cz, nahráno 26. 10. 2026; předchozí číslo 9/2026 přesunuto do roku 2026 v gridu, počet vydání v poznámce pod archivem 70; tiráž (redakce Alena Brantová, rada Zavřel, Kusá, Hartman) beze změny **PečkyBot:** index doplněn o 72 starších jednání z úřední desky (zápisy rady 2015–2016, usnesení ZM 2015–2021; ≈ 900 úryvků) a podstránky Kdo vede Pečecké noviny, Zhlédnutí záznamů, Odpracované hodiny, Nejdelší body jednání; rejstřík 1,6 → 2,0 MB (6 020 úryvků)

2. listopadu 2026 (Kalendář: Pramínek Dobřichov z Facebooku). Na žádost uživatele projit účet Komunitní centrum Pramínek (Události, záložka Fotky, plakát „Listopad v komunitním centru Pramínek“, plakáty Švadlenka, Komunitní kavárna a Průvod podzimníčků). `kalendar/akce.json`: 30 nových záznamů (Komunitní kavárna 8. a 15. 11., Švadlenka 10. 11., Tvořivý listopad 13./18./20. 11., Ukulele 5. a 26. 11., Zpívání 19. 11., Bandování 2. a 30. 11., Hravé muzicírování pro děti 5./19./26. 11., Průvod podzimníčků 6. 11. (MŠ Sluníčko Dobřichov), Tvoření s Jitkou 9. a 23. 11. bez času, Jóga st+ne a Filatelistický kroužek út v listopadu jako kurz, Krabice od bot 23. 11.–7. 12. jako kurz); u 33 termínů Zálesáku od 3. 11. čas 17:00 → 17:15 podle novějšího plakátu. Jóga a filatelie zapsány jen na listopad, plakát jiné měsíce neuvádí. `update-kalendar.py` včetně synchronizace Google proběhl (30 založeno, 33 upraveno).

2. listopadu 2026 (druhá kontrola sociálních sítí téhož dne, bez Událostí a Fotek). `content/owebu.html`: znovu přečteny počty a data u všech 55 odkazů (Facebook z `creation_time`, skupina Máme rádi Pečky z řazení „nové příspěvky“, Instagram z `<time>` prvních 5–6 příspěvků, YouTube z playlistu Zasedání ZM); změněny počty u 9 účtů a data u 6 účtů (viz řádek ve „Stav sekcí“). `content/volby2026.html`: osm překrývajících se odkazů beze změny. `content/youtube.html` obnoven (33 záznamů, 9 163 zhlédnutí, nejvíc ZM 6/2026 – 960). Hledání nových akcí a změn provozu v Událostech a záložce Fotky v tomto běhu neproběhlo.

2. listopadu 2026 (kontrola sociálních sítí). `content/owebu.html`: u 48 Facebook/Instagram/YouTube účtů přečten počet sledujících a datum posledního příspěvku (Facebook z `creation_time`, Instagram z `<time>` prvních příspěvků); změněny počty u 10 účtů (PEČKY město v Polabí 1,6 tis., Pravoslavná obec 319 členů, Pečecké služby 815, AFK FB 656, AFK IG 361, NAŠE PEČKY – komunita 536, U Stříkačky 524, Nejen kavárna u Radu 518, streetpeopleofpecky 1 195, YouTube 100) a data u Města Pečky, Máme rádi Pečky, U Marka, Pramínku FB a IG, AFK, Pravoslavné obce a dalších. U Instagramu streetpeopleofpecky, Nejen kavárna u Radu a Western Saloon se datum posledního příspěvku nepodařilo přečíst, zůstalo beze změny. `content/volby2026.html`: osm překrývajících se odkazů beze změny. `content/youtube.html` obnoven (33 záznamů, 9 160 zhlédnutí). Hledání akcí v Událostech a Fotkách u jednotlivých účtů neproběhlo (jen čtení počtů a dat).

2. listopadu 2026 (denní kontrola Na oběd). U Marka: zapsáno denní menu z 2. 11. 2026 (polévka, 12 jídel, přílohy) přepsané z fotografie na Facebooku (`naobed/data/u-marka-pecky/2026-11.json`, `naobed/menu.json`). Siňorita (poslední menu 29. 10.) a U Stříkačky (30. 10.) bez nového menu, označeny jako zkontrolované. Školní jídelna už měla dnešní jídelníček.

1. listopadu 2026 (úprava stránky Usnesení, zatím bez odkazu). Přidány nepřijaté návrhy (81 z archivu usneseni.cz do `usneseni/neprijata.json` + 2 z `rejected_vote` v `jednani/pecky-jednani.json`) s filtrem Výsledek a štítkem „Nepřijato“; karty jsou sbalené (datum | nadpis, „+“). Změněno: `content/usneseni.html`, `usneseni/update-hlasovani.py`, `usneseni/README.md`.

1. listopadu 2026 (úprava Domů). Widget „Dnes“: když dnes nezbývá žádná akce, ukáže se nejbližší další den s chipem (zítra / pozítří / za N dní) a jeho událostmi (`assets/common.js`, popis v `domu/README.md`).

1. listopadu 2026 (Usnesení, rozpočtová opatření). Na `/usneseni/` přibyl u usnesení k rozpočtovým opatřením sbalovací blok s důvodovou zprávou a ručně sestaveným shrnutím změny rozpočtu v titulku (`usneseni/rozpocet-shrnuti.json`, 30 usnesení s úplnými částkami); dále jména hlasujících u usnesení zastupitelstva (`usneseni/hlasovani.json`, `hlasovani-rucne.json`, generátor `update-hlasovani.py`).

1. listopadu 2026 (nová stránka Usnesení, zatím bez odkazu). Založena `/usneseni/` (`content/usneseni.html`, `usneseni/README.md`, záznam v `EXTRA_PAGES` v `scripts/build.py` s `noindex`, mimo navigaci a sitemapu): seznam všech 2 828 usnesení rady a zastupitelstva od 4/2021 z `jednani/pecky-jednani.json` s fulltextem, filtrem orgánu a roku, štítkem výsledku a odkazem na jednání. Klasifikace výsledku usnesení přesunuta z `content/jednani.html` do `assets/helpers.js`, aby ji sdílely obě stránky.

1. listopadu 2026 (Lidé, fotky z Pečeckých novin 9/2018). Ze str. 8 (kandidáti NAŠE PEČKY 2018) vyříznuto 10 portrétů do `volby/2018/zastupitele/` (Janáčková, Schürzová, T. Drška, J. Drška, B. Kozáková, Vlk, Jiroudková, Kynclová, Crkalová, Vaz Santos) a doplněno do `lide/people.json` jako `photos` s ročníkem 2018 a zdrojem; těmto lidem dosud žádná fotka v adresáři nechyběla jinak. Doplněno ještě 9 portrétů kandidátů ODS ze str. 10 (Homan, Strnad, Kusý, Lazar, Vaníček, Šíma, K. Holub, Hof, Š. Růžička) a u Janáčkové, Schürzové a Vlka připojeny dosud nepropojené fotky z 2022; do `lide/sources.json` přidán zdroj FB skupiny Pravoslavné obce. Dále připojeno 25 dosud nepropojených portrétů z `volby/2022/zastupitele/` (15 ODS ze str. 9, 10 NAŠE PEČKY ze str. 11 Pečeckých novin 9/2022).

1. listopadu 2026 (Monitoring Facebooku města, měsíční běh). Říjen 2026 dokončen: 35 příspěvků (5 nových z 27.–30. 10. s popisy, počty reakcí u ostatních obnoveny); archiv má 96 měsíců a 2 103 příspěvků. Změněno: `content/fbmonitoring.html` a stránka Monitoring (generováno `summary.py`), `lastmod` v `scripts/build.py`, rozsah zdroje v `o-webu/facebook-monitoring/README.md`, řádek O webu ve „Stav sekcí“.

1. listopadu 2026 (úprava Domů, témata bannerů). Zvýraznění částek zahrnuje i „/m²“ (celé „52 Kč/m²“). Zmínky „parc. č. N“ v tématech bannerů „Z rady města“ / „Ze zastupitelstva“ jsou odkazy do katastru (`_odkaz_parcely()` v `scripts/build.py`, mapa `jednani/parcely-odkazy.json`); popsáno v `jednani/automation-katastr-parcely.md`.

1. listopadu 2026 (úprava Domů, vzhled bannerů). Štítky (`.tag`) na bannerech s barevným pozadím jsou globálně bílé s barvou banneru (dřív žlutý chip na slate banneru a nízký kontrast „ZÍTRA“ na bordó). Témata v bannerech „Z rady města“ / „Ze zastupitelstva“: build (`_zvyrazni()` v `scripts/build.py`) zvýrazní částky v Kč a procenta žlutým `<mark>` (`.banner mark` v `assets/styles.css`); ručně `==text==`, popsáno v `jednani/INSTRUKCE-shrnuti-schuzky.md`.

1. listopadu 2026 (úprava Domů). Banner příštího zasedání zastupitelstva: jednořádková poznámka nahrazena odrážkami (jednání je veřejné, živý přenos a záznam, dotazy přes chat na YouTube nebo telefonicky). Telefon se bere z `lide/people.json` (tajemnice, `nepovimovap`) přes `_zm_poznamky()` v `scripts/build.py`; styl `.banner-points` v `assets/styles.css`.

1. listopadu 2026 (úprava Lidé). `lide/people.json`: u tajemnice Bc. Pavlíny Nepovímové doplněno `bio` — její mobil +420 607 025 406 je v příloze „odkaz na YouTube“ k pozvánkám na zasedání zastupitelstva uveden jako telefonní kontakt v době zasedání (ověřeno u 26 příloh od ZM 9. 2. 2022 po ZM 7. 10. 2026). `lide/sources.json`: nový zdroj `uredni-deska-youtube-zm-7-10-2026`. `README.md`: řádek Lidé ve „Stavu sekcí“.

25. října 2026 (týdenní kontrola `DoPecek-update`). Jednání: do `jednani/pecky-jednani.json` přidána Rada 38/2026 (26. 10. 2026) jen s pozvánkou (14 bodů, bez zápisu, `time` 15:00); ZM 3/2026 bez videa na YouTube (ověřeno hledáním v playlistu), ZM 2/2026 má časové značky u 14 z 16 bodů (body 8 a 9 v popisku videa kapitolu nemají). Pozemky, Kalendář (+1 událost Rada 38/2026, synchronizováno do Google), absence a Prostory přegenerovány, Prostory beze změny. Výbory a komise: nový zápis nebyl, složení sedí s Lidmi. Smlouvy: skupina 184 smluv / 104 408 592 Kč, úřad 48 / 33 749 163 Kč; přidána smlouva o plavecké výuce ZŠ (7. 10. 2026, 352 473 Kč), přepsána tabulka Největší smlouvy; nárůst o 30 záznamů oproti 154 na webu je k ověření. Zakázky: 193 výsledků beze změny (ověřena první stránka). Pečecké noviny: archiv končí 9/2026, 10/2026 nenalezeno. Dokončeno 25. 10. 2026 (druhý běh): sociální sítě (O webu, 50 účtů; Volby 2026 bez změny), Úřední deska (shoduje se s monitoringem), Monitoring Facebooku (říjen do 23. 10., beze změny), Aktuality města (přidáno 5 přednášek a 1 akce do Kalendáře). Aktuality Pečeckých služeb přečteny i s archivem u typů Havárie, Odpady, Oznámení a Zapisování stavů vodoměrů (havárie a odstávky odpovídají Voda, svozy a zapisování stavů jsou v Kalendáři). Ověřeno znovu: Facebook (AFK, Vinotéka, Máme rádi Pečky, PEČKY Polabí, DC Glow) — data z dnešního dne potvrzena; Švejnohová 24. 10. potvrzena; YouTube 99 odběratelů, poslední ZM video 7. 10. 2026. Místa a pořadatelé přednášek a tvoření doplněny z plakátů; jen přednáška Pouť do Říma má místo odvozené od série spolku. Nepotvrzeno zůstává: datum posledního příspěvku u ZUŠ, Tenis Spartak, Hasičů a několika dalších stránek bez čitelného data.

20. října 2026, noc (týdenní kontrola `DoPecek-update`). Jednání: usneseni.cz beze změny (Rada 37/2026 z 19. 10. jen s Pozvánkou, nové jednání ani zápis nepřibyly); výbory, komise i školská rada beze změny; YouTube playlist ZM bez nového videa (ZM 3/2026 z 25. 5. dál chybí v playlistu), žádné nadcházející ZM. Tělocvična: zkontrolováno, beze změny (Aktuality města žádnou zprávu o zastavení stavby neobsahují). Smlouvy: nová smlouva 19. 10. 2026 (SZIF, 275 275 Kč) přidána do tabulky; počet smluv skupiny klesl 182 → 154 (úřad 47 → 48); souhrnná čísla přepsána na 154 smluv · 96 525 509 Kč (skupina) a 48 smluv · 33 749 163 Kč (úřad) na pokyn autora. Zakázky: beze změny (193 výsledků, 13 P##V ID ve snímku). Pečecké noviny: nejnovější je 9/2026, 10/2026 zatím nevyšlo. Úřední deska: 3 nové dokumenty (`493257`, `493185`, `491821`), přílohy staženy, Monitoring přegenerován; nic pro Prostory, Pozemky ani Tělocvičnu. Aktuality města: všechny akce už v Kalendáři; odstávky elektřiny 21. 10. a nález kola jen zmíněny. Kalendář: zápasy AFK Pečky znovu staženy (14 nových výsledků, nový venkovní zápas B týmu 21. 11.), generátor přeskakuje záznam bez soupeřů (prázdný řádek mladší přípravky 11. 10.), Google kalendář synchronizován. Sociální sítě: pokrývá denní naplánovaný úkol (poslední běh 20. 10.).

16. října 2026 (týdenní kontrola `DoPecek-update`, Zakázky). Hlídač veřejných zakázek hlásí beze změny 193 výsledků, všech 13 ID viditelných ve výpisu je v `zakazky/pecky-zakazky-ids.json`; do snímku doplněn jen údaj `snapshot_date` a `note`, web beze změny.

15. října 2026 (kontrola Jednání). Doplněn zápis RM 36/2026 (12. 10.; UR-322 až UR-326, docházka 6 ze 7, délky bodů) do `jednani/pecky-jednani.json`; ZM 7/2026 dostalo časové značky videa u všech 8 bodů. Kalendář (Google synchronizován) a `absence.json` přepočítány. Prostory: logopedie v čp. 292 pronajata od 30. 10. (UR-323), nájem vinotéky v Domě služeb ukončen k 31. 12. (UR-325). Tělocvična: nový řádek 12. 10. 2026 (bod 3 RM 36/2026, bez usnesení). Pozemky, nejdelší jednání: beze změny.

6. října 2026, večer (Tělocvična, starší zápisy Rady 2015–2016; na žádost uživatele). V `jednani/starsi-jednani.json` dohledán zhotovitel stavby kuchyně DMC CZ, s.r.o. (RM 25. 9. 2015), technický dozor, úvěr 18 mil. Kč, dodatky z 8/2016 (vč. PD skutečného provedení od A11) a ZM 5/2016. `content/telocvicna.html`: sedm nových řádků v „Historii projektu“, úvod, gap-callout a první callout „Otevřené otázky“; `telocvicna/README.md`: nová podsekce a upravené „Co hlídat dál“. Zápisy nezmiňují piloty ani kolaudaci kuchyně.

5. října 2026 (týdenní kontrola `DoPecek-update`). Jednání: usneseni.cz beze změny (Rada 35/2026 z 5. 10. a ZM 7/2026 ze 7. 10. zatím jen s Pozvánkou; živý přenos ZM 7/2026 už v datech je), výbory, komise i školská rada beze změny. Tělocvična: program RM 35/2026 (body 10, 14, 15) i ZM 7/2026 (bod 3) už v sekci je, beze změny. Kalendář: nová akce Vítací koncert v ZUŠ Pečky (20. 10.) z Aktualit města, 7 nových výsledků zápasů AFK; Google kalendář synchronizován. O webu a Volby 2026: počty sledujících a data aktivity u 26 účtů, Western Saloon Pečky (IG) má nově datum posledního příspěvku. Pečecké noviny (nejnovější 9/2026), Zakázky (193 výsledků, všech 13 viditelných ID ve snímku) beze změny. Smlouvy: žádná nová smlouva (nejnovější 7. 9.), ale dotaz na skupinu nyní vrací 152 smluv / 95 486 534 Kč místo 182 na webu — čísla ponechána, k rozhodnutí.

3. října 2026 (Kalendář, plakát Pramínku; na žádost uživatele). Z plakátu „Říjen v komunitním centru Pramínek“ (Facebook Komunitní centrum Dobřichov Pramínek, příspěvek z cca 30. 9. 2026) přepsáno do `kalendar/akce.json` 11 nových záznamů (pořadatel `maminky-sobe`) a doklad přidán k Hrátkám s batolátky (1., 8., 15., 22. 10.), Kaštanové masti, Kožedělné dílně a kavárně 4. 10. Plakát neuvádí čas u Mozkového joggingu, Tvoření s Jitkou a kavárny 17. 10. (`time: null`); Drakiáda je „na Píchoře“. Google kalendář synchronizován.

2. října 2026, večer (Tělocvična, příprava stavby 2025; na žádost uživatele). Z Facebooku města 2025 promítnuty do
`content/telocvicna.html` tři příspěvky (31. 10., 11. 11., 21. 11. 2025) jako nová tabulka „Příprava stavby na podzim 2025“:
zeď u ZŠ jako podmínka zahájení, zadávací řízení (nabídky do 15. 12. 2025), plánovaná žádost o dotaci NSA až 30 mil. Kč.
K ověření příště: zda a s jakým výsledkem byla dotace NSA podána.

3. října 2026, noc (Monitoring Facebooku, rok 2019). Staženy a popsány měsíce 2019-01 až 2019-12 (309 příspěvků, pole `popis`
u každého); stránka Monitoring má teď 93 měsíců (2019-01 až 2026-09), 2 035 příspěvků. Přenos dat opět jedním staženým souborem
(smazán po běhu).

3. října 2026, noc (Monitoring Facebooku, rozsah grafu v adrese; na žádost uživatele). Zvolený rozsah se ukládá do URL: `?graf=roky`, `?graf=30dni`
(výchozí „Od začátku“ bez parametru); lze kombinovat s kotvou (`?graf=roky#fb-y-2022`).

3. října 2026, noc (Monitoring Facebooku, kotvy v grafu; na žádost uživatele). Sloupec grafu je odkaz na měsíc (`#fb-yyyy-mm`), rok (`#fb-y-yyyy`)
nebo den (`#fb-d-yyyy-mm-dd`): skript rozbalí měsíc, zvýrazní cíl a posune ho pod sticky nadpisy; fungují i kotvy v adrese.

3. října 2026, noc (Monitoring Facebooku, přepínač grafu; na žádost uživatele). Pod grafem segmentový přepínač rozsahu: Od začátku (měsíce) /
Po letech / Posledních 30 dní (dny do posledního zachyceného příspěvku, 30. 9. 2026). Osa y má dílky podle rozsahu dat (`bar_svg` v `summary.py`).

3. října 2026, noc (Monitoring Facebooku, graf; na žádost uživatele). Na stránce Monitoring hned za perexem statický SVG graf počtu příspěvků
po měsících (osa x čas, osa y počet, maximum březen 2020 zvýrazněno; `render_chart` v `summary.py`, bez externích knihoven).

3. října 2026, noc (Monitoring Facebooku, úprava stránky; na žádost uživatele). Tabulka měsíců na stránce Monitoring rozdělena po letech:
každý rok má sticky `h3` „2026 (189 příspěvků)“ a vlastní tabulku (`render_page` v `summary.py`); „Celkem“ je pod tabulkami jako řádek textu.

3. října 2026, noc (Monitoring Facebooku, milník; na žádost uživatele). Do `o-webu/facebook-monitoring/README.md` (sekce Milníky profilu)
a na stránku Monitoring (řádek na konci detailu měsíce 2018-11, konstanta `EVENTS` v `summary.py`) zapsána událost „Založení facebooku
města“ — 20. 11. 2018. Do počtů příspěvků se nezapočítává.

3. října 2026, noc (Lidé, z monitoringu Facebooku 2018; na žádost uživatele). U Aleny Švejnohové doplněna funkce předsedkyně Dobrovolného
svazku obcí Pečeckého regionu (zpráva starostky z 27. 11. 2018); nová organizace `dso-pececkeho-regionu`, vazba bez data volby a bez
příznaku „aktuální“ (zdroj neříká, zda funkci vykonává dosud), nový zdroj ve `sources.json`.

3. října 2026, noc (Monitoring Facebooku, rok 2018). Facebookový profil města má nejstarší dostupné příspěvky z 20. 11. 2018 —
feed se při scrollování zastavil, dřívější příspěvky se nenačítají. Staženy a popsány měsíce 2018-11 a 2018-12 (33 příspěvků);
stránka Monitoring má teď 95 měsíců (2018-11 až 2026-09), 2 068 příspěvků. Starší roky nemá smysl stahovat.

3. října 2026, noc (Pečecké noviny, na žádost uživatele). Ve výpisu archivu nový oddělovač „Noviny zdarma do schránek“ mezi čísly
červenec–srpen 2021 a září 2021 (roznos do všech schránek od 9/2021) a na konci stránky callout s odkazy na tři příspěvky Města Pečky
na Facebooku (10. 4. 2020, 11. 6. 2021, 10. 9. 2021).

3. října 2026, noc (Tělocvična + Lidé, z monitoringu Facebooku 2020; na žádost uživatele). Tělocvična: dva řádky v „Historii projektu“
(1. 7. 2020 schválená studie na webu města, 23. 11. 2020 Česká cena za architekturu pro autory studie); opraveno řazení tabulky
(červen 2022 zpět nahoře). Lidé: u Jaroslava Kučery doplněna Cena starostky města Pečky z 27. 1. 2020 za správu radničních hodin.

3. října 2026, noc (Monitoring Facebooku, rok 2020). Staženy a popsány měsíce 2020-01 až 2020-12 (324 příspěvků, pole `popis`
u každého); stránka Monitoring má teď 81 měsíců (2020-01 až 2026-09), 1 726 příspěvků. Přenos dat opět jedním staženým souborem
(smazán po běhu). Stahování selhalo napoprvé kvůli jinému rozměru okna — kliknutí na filtr se musí kontrolovat screenshotem.

3. října 2026 (Lidé, na žádost uživatele). Doplněn Jaroslav Kučera (†27. 7. 2023, správce věžních hodin města, zaměstnanec Pečeckých služeb)
s poznámkou o úmrtí; zdroj příspěvek města na Facebooku (přímý odkaz doplněn 3. 10. 2026). Uživatel psal „Jan“,
oznámení města uvádí křestní jméno Jaroslav. Celkem 441 osob.

3. října 2026 (Tělocvična + Lidé, z monitoringu Facebooku 2021; na žádost uživatele). Tělocvična: dva řádky 2021 v „Historii projektu“
(22. 2. výběr dodavatele PD, 17. 9. veřejná prezentace PD); příspěvek z 30. 3. 2021 s tělocvičnou nesouvisí. Lidé: nový záznam
Vladimír Hoza (†27. 1. 2021) s poznámkou o úmrtí. Úmrtí osob bez veřejné funkce (J. Kučera 2023, Z. Kašparová 2023) do Lidí nezapsána.

3. října 2026 (Monitoring Facebooku, rok 2021). Staženy a popsány měsíce 2021-01 až 2021-12 (251 příspěvků, pole `popis`
u každého); stránka Monitoring má teď 69 měsíců (2021-01 až 2026-09), 1 402 příspěvků. Přenos dat opět jedním staženým souborem
(smazán po běhu).

2. října 2026, večer (Monitoring Facebooku, roky 2023 a 2022). Staženy a popsány měsíce 2022-01 až 2023-12 (519 příspěvků, pole `popis`
u každého); stránka Monitoring má teď 57 měsíců (2022-01 až 2026-09), 1 151 příspěvků. Data z prohlížeče se přenesla jedním
souborem staženým z karty Facebooku (výstup nástroje má limit ~1 500 znaků) — soubor po běhu smazán.

2. října 2026, večer (Monitoring Facebooku, rok 2025). Staženy a popsány měsíce 2025-01 až 2025-12 (271 příspěvků, pole `popis`
u každého); stránka Monitoring má teď 21 měsíců (2025-01 až 2026-09), 460 příspěvků. Menu: žádné (rozhodnutí uživatele).

2. října 2026, noc (Monitoring Facebooku, rok 2024). Staženy a popsány měsíce 2024-01 až 2024-12 (172 příspěvků, pole `popis`
u každého); stránka Monitoring má teď 33 měsíců (2024-01 až 2026-09), 632 příspěvků.

2. října 2026, večer (Monitoring Facebooku, úprava obsahu stránky). Místo výňatků z textu je v tabulce příspěvků krátký ruční
popis (nové pole `popis` v JSON, doplněno u všech 189 příspěvků), takže se na web nedostanou jména ani telefony z původních
textů; zrušeno zvýraznění rozbaleného řádku při najetí myší. Pole `popis` se píše při sběru každého nového měsíce.

2. října 2026, večer (O webu → Monitoring Facebooku, úprava stránky). Tabulka zjednodušena na Měsíc | Příspěvků; řádek měsíce je
klikací (rozbalí rozpad podle typu v pevném pořadí + tabulku Datum | Obsah s výňatkem a odkazem na FB, pod ním
👍 💬 ♺ a typ). Generuje `summary.py` do `content/fbmonitoring.html` (inline CSS + malý JS v obsahu stránky).

2. října 2026, večer (O webu → Monitoring Facebooku, na žádost uživatele). Doplněny měsíce 2026-01 (19 příspěvků) a 2026-02
(12); stránka Monitoring má teď 9 měsíců, 189 příspěvků (`summary.py` → `content/fbmonitoring.html` → build).

2. října 2026, večer (O webu → Sociální sítě + nová stránka Monitoring, na žádost uživatele). Pod položku „Facebook — Město
Pečky (oficiální)“ přidán podřádek s odkazem na novou stránku `/o-webu/facebook-monitoring/facebook-mestopecky/`
(`content/owebu.html`, ne vnořený `<a>`, ať nerozbije počítání `class="qlink"` v kontrole sociálních sítí). Stránka
(`content/fbmonitoring.html`, registrace `EXTRA_PAGES['fbmonitoring']` ve `scripts/build.py`) vypisuje sestupně
tabulku měsíců „2026 Březen“…: počet příspěvků, typy, sdílení z cizích profilů, celkem 158. Tabulku generuje
`summary.py`; po každém novém měsíci spustit `summary.py`, `build.py` a přepsat `lastmod` v EXTRA_PAGES.

2. října 2026, večer (Tělocvična, z Facebooku květen–září; na žádost uživatele). Staženy měsíce 2026-05 až 2026-09
(114 příspěvků, `o-webu/facebook-monitoring/facebook-mestopecky/`). Do `content/telocvicna.html` promítnuty čtyři
příspěvky: 1. 6. (uzavírka ulice K. Havlíčka Borovského), 4. 6. (zahájení stavby), 30. 7. (návštěva náměstka
hejtmanky Skopečka) a 23. 9. (reakce vedení města — právní stanovisko, dokumentace). Prověřeno v Chrome: vyjádření vedení
města k pozastavení stavby bylo zveřejněno 3. 9. 2026 v 16:50, ne 4. 9. v 0:20 — opraveno na stránce i v
`telocvicna/README.md`. Ostatní FB kandidáty (Volby, Plán/Zakázky, Jednání, Kalendář) zatím nezpracovány.

2. října 2026, odpoledne (Tělocvična + nový monitoring Facebooku, na žádost uživatele). Založen
`o-webu/facebook-monitoring/` (README + `facebook-mestopecky/2026-03.json`, 22 příspěvků; JSON a `media/` v
`.gitignore`, jen lokálně). Z března promítnuto do Tělocvičny video „Nová tělocvična schválena!" (5. 3. 2026)
spolu se zápisem ZM 1/2026 (UZ-2-1/26) — v `content/telocvicna.html` nový řádek „4.–5. 3. 2026“. Zprávy typu
odstávka vody se nezpracovávají (rozhodnutí uživatele). Při příštím běhu monitoringu se na konci ptát, co s nalezenými
kandidáty do jiných sekcí.

2. října 2026 (kontrola sociálních sítí na žádost uživatele, skill
`DoPecek-socialni-site-check`). **O webu + Volby 2026:** 36 účtů,
počty se změnily u 7 (např. Švejnohová 961, skupina NAŠE PEČKY - komunita
520, Pečky NEXT FB 315), nová aktivita u 7 (2. 10.) a 2 (1. 10.);
Instagram čten přes `<time datetime>` dlaždic 1–5; YouTube 95 odběratelů,
beze změny. **Kalendář:** nové akce nenalezeny (všechny nalezené už v
`kalendar/akce.json`).

1. října 2026 (týdenní kontrola všech zdrojů, skill `DoPecek-update`).
**Jednání:** na usneseni.cz nová Rada 35/2026 (5. 10., 15:00, obřadní síň)
s Pozvánkou — 18 bodů, mj. bod 10 Dodatek č. 2 k SoD (informace), 14 TDS
a 15 KBOZP (dodatky č. 1 k příkazním smlouvám); zapsáno do
`pecky-jednani.json` (292 jednání). ZM 7/2026 (7. 10.) beze změny, živý
přenos je na kanálu. Video k ZM 6/2026 a značky videa jsou kompletní.
**Výbory:** nový zápis Kontrolního výboru z 28. 8. 2026 (sken, OCR ověřený
proti obrázku; 5 z 7 přítomno, bez usnesení; podklady ke stavbě —
protokol TDI o jádrovém vrtání piloty č. 102, výzva Atelier 99, e-maily
A99/Elsa consulting a Iora) — `vybory.json` má 49 jednání. **Komise a
školská rada:** beze změny. **Tělocvična:** dva nové řádky v tabulce
„Zastavení stavby v roce 2026" (28. 8. zápis KV a 5. 10. pozvánka RM 35)
+ podsekce v `telocvicna/README.md`. **Kalendář:** Rada 35/2026 a
Kontrolní výbor 28. 8. přidány (Google synchronizován), AFK zápasy 5 nových
výsledků, aktuality AFK bez změny; žádná nová akce s budoucím datem na
Facebooku/Instagramu (Události i čerstvé příspěvky pořadatelů). **O webu +
Volby 2026:** 36 účtů, počty změněny u 7, nová aktivita u 15, Instagram
načítán pomalu (počty z meta popisu, data z `<time datetime>`).
**Pečecké noviny:** archiv končí 9/2026, vydání 10/2026 zatím není.
**Smlouvy:** žádná nová smlouva; skupina ukazuje 181 smluv (web 182) —
pokles o 1, čísla na webu nepřepsána, k rozhodnutí uživatele; hodnota
skupiny 103 017 144 Kč (web 102 416 276), úřad 47 smluv, 33 473 888 Kč
(web 33 132 977) — počet beze změny, hodnota vyšší. **Zakázky:** žádné
nové P##V ID, ale Hlídač hlásí 188 výsledků (dřív 214), P##V ID jsou ve
výpisu jen u 13 nejnovějších záznamů, detail zakázky vyžaduje registraci
a „poslední změna" je u zakázky Dostavba (MARHOLD, 168 614 851 Kč)
19. 9. 2026 a u dvou dalších (ZEPRIS 23 213 64x Kč, CE-DA stezka
15 425 714 Kč) 16. 9. — web ukazuje starší data, k ověření ručně.
`python3 scripts/build.py` bez chyby.

30. září 2026, večer (O webu — nový zdroj, na žádost uživatele). Do Sociální sítě
přidána FB skupina Hospůdka na hřišti Velké Chvalovice (624 členů, poslední příspěvek
26. 9. 2026) — `content/owebu.html` (řádek řazen podle počtu členů), `sources.json`
(`facebook-group-hospudka-na-hristi`). Seznam má nově 36 účtů a skupina je tím součástí
týdenní kontroly (ta bere seznam z `content/owebu.html`). Zkontrolována na akce pro
Kalendář: záložka Události bez nadcházejících, poslední pozvánka (Rozloučení s létem
27. 9.) už proběhla — nové akce pro Kalendář: žádné nalezeny (poznámka v
`kalendar/README.md`). Do Volby 2026 se nepromítá (není volební uskupení).

30. září 2026, večer (Jednání + Tělocvična — pozvánka ZM 7/2026). Pozvánka na Zastupitelstvo 7. 10. 2026 je PDF
(čte se přes `fetch` z usneseni.cz a rozbalení streamů); z ní doplněn program 7 bodů do `pecky-jednani.json`
(+ UUID, odkaz na pozvánku, `links.livestream`). Bod 3 „Dodatek č. 2 k SoD“ promítnut do Tělocvičny (nový řádek
„7. 10. 2026 — plánováno“); obsah a cena dodatku z pozvánky nevyplývají. Kalendář i absence přegenerovány.

30. září 2026, večer (Lidé — sociální a bytová komise, na žádost uživatele). Doplněny vazby členů
**Komise bytové 2010–2019** a **Komise pro sociální oblast a zdravotnictví 2018–2019** z jmenovacích seznamů rady
města v Pečeckých novinách (RM 29. 11. 2010, 24. 11. a 8. 12. 2014, listopad 2018): 24 vazeb a 1 nová osoba
(Mgr. Petra Šetková); ostatní členové už v Lidech byli (celkem 427 osob, 801 vazeb; `node lide/validate.mjs`
bez chyb). Komise zápisy nezveřejňují, členství je doloženo jen jmenováním; obě zrušila rada města v létě 2019
a členy nové Komise pro otázky sociální, zdravotní a bytové z let 2019–2022 zdroje neuvádějí (mezera).
Popis v `lide/README.md`.

30. září 2026, večer (Lidé — členové komisí 2018–2022, na žádost uživatele). Ze zápisů komisí
(`jednani/komise.json`) doplněno do Lidí 10 nových osob a 57 vazeb (52 členských, 5 předsedů) u Komise sportovní,
Komise stavebně-dopravní (+ životního prostředí), Komise pro kulturu a vzdělávání a Sboru pro občanské záležitosti
za volební období 2018–2022 (celkem 426 osob, 777 vazeb; `node lide/validate.mjs` bez chyb). Mandát počíná
19. 11. 2018 (RM, komise jmenované po ustavení ZM; datum doloženo u SPOZ), pozdější členové mají první doložené
jednání; konec 14. 11. 2022 (nové komise UR-436 až UR-442-45/22). U vazeb se počítá docházka. Oprava
`jNameKey()` v `assets/helpers.js` (jména s „, DiS.“ a tituly arch./M.Sc./MBA/MPA se nepárovaly) — týká se i
docházky u výborů a stávajících komisí. Popis v `lide/README.md`.

30. září 2026, večer (Kalendář — komise a školská rada, na žádost uživatele). Do Kalendáře
přibylo 83 jednání: komise rady města, pracovní skupina pro oslavy 100 let, Sbor pro občanské záležitosti
(`jednani/komise.json`, 49) a školská rada ZŠ Pečky (`jednani/skolska-rada.json`, 34, pořadatel `zs-pecky`);
výbory (48) už v kalendáři byly. Kategorie `vybor`, titulek je název orgánu (u společného jednání dvou
orgánů oba názvy), odkaz vede na trvalý odkaz jednání. `build_vybory_events()` v
`kalendar/scripts/update-kalendar.py` čte všechny tři soubory; celkem 131 událostí orgánů, 4338 událostí
v kalendáři. Google Kalendář: dry-run ukázal 83 k založení, 0 změn a 0 mazání; ostrá synchronizace
spuštěna hned. **Do budoucna:** nová jednání komisí a školské rady se po vytěžení přidávají jako události
(poslední krok `DoPecek-komise-check`, `jednani/README.md` → „Kontrola nových zápisů komisí“ a „Školská
rada“, `kalendar/README.md`). `content/kalendar.html`: doplněný výčet zdrojů.

30. září 2026, večer (Lidé + Jednání — školská rada, na žádost uživatele). Do sekce
Lidé doplněny osoby a **začátky mandátů členů školské rady ZŠ Pečky** (2008–2026): 8 nových
osob (Klára Literová, Lucie Charousová, Pavel Břečka, Romana Kubinová, Lenka Bitrmanová,
Vlastimil Procházka, Petr Hovorka, Ludmila Podlešáková) a 32 nových či upravených vazeb
`zs-pecky` (celkem 720 vazeb, 416 osob; `node lide/validate.mjs` bez chyb). Začátek mandátu
zástupců zřizovatele je datum usnesení rady města (29. 11. a 13. 12. 2010, 24. 11. 2014,
5. 12. 2022, 10. 11. 2025 — starší z Pečeckých novin), volených rodičů datum voleb
(14. 9. 2009, 11. 3. 2011, 23. 10. 2014), u pedagogů první doložené jednání. **Funkční období
současné rady začalo 5. 1. 2026** (RM 1/2026, bod 15 „Složení školské rady“ — podle volebního
řádu tím rada města stanoví počátek tříletého mandátu); předsedkyně Michaela Trčková od
5. 2. 2026, předtím Hana Kuprová (od 17. 1. 2023) a Martin Jedlička (2011–2014, 2015–2023).
Iveta Minaříková z rady 2014–2019 je Bc. Iveta Dvořáková (`dvorakovai`, dřívější příjmení).
`jednani/skolska-rada.json`: příjmení členů z let 2009–2014 nahrazena celými jmény (podle
voleb a jmenování), přibyly klíče `election_rules`, `elections` (volby 2009, 2011, 2014,
2019, ustavení 2026) a `other_decisions`; ostatní dokumenty ze stránky ŠR (volební řád 2025,
výsledky voleb, výroční zprávy 2016–2018) staženy do `jednani/Data/skolska-rada-dokumenty/`.
Nerozpoznaní členové (Astrová, Taxová, Korouš, Hájková) zůstávají příjmením. Popis v
`lide/README.md` → „Školská rada ZŠ Pečky — členové 2009–2026“.

30. září 2026, večer (Jednání — školská rada, na žádost uživatele). Zápisy
školské rady ZŠ Pečky z webu školy (zspecky.cz → Zápisy a dokumenty ŠR) jsou
stažené do `jednani/Data/{datum}-skolska-rada/` (43 souborů, `Data/` je v
`.gitignore`) a vytěžené do nového `jednani/skolska-rada.json` (34 jednání
7. 9. 2009 – 28. 8. 2026, 61 usnesení) a zařazené do filtru „Komise“ na stránce Jednání
(trvalé odkazy `#skolska-rada-…`). Většina zápisů před 2023 jsou skeny (OCR), u 2009–2016
nízké rozlišení; jména členů jsou do 2014 a 2019–2022 jen příjmením, jak je píše zápis.
Zápis 7. 11. 2024 obsahuje diskuzi o personální záležitosti konkrétního zaměstnance —
záměrně nepřepsána. U jednání per rollam (2020–2022) zápis nejmenuje členy. Ve
`content/lide.html` se u členů školské rady počítá docházka; do `content/telocvicna.html`
přibyly dva řádky (17. 1. 2023, 28. 8. 2026) a tabulka se přejmenovala na „Tělocvična
v komisích rady města a ve školské radě“. Nový skript
`jednani/scripts/skolska-rada-check.py`, zapojený do skillu `DoPecek-komise-check`;
postup v `jednani/README.md` → „Školská rada“. `python3 scripts/build.py` bez chyby.

30. září 2026, večer (Jednání — komise, na žádost uživatele). Nově se
sledují zápisy komisí rady města z pecky.cz (Rada města → Komise RM) za obě
volební období, 2018–2022 i 2022–2026. Nový soubor `jednani/komise.json`
(49 jednání, 102 usnesení a doporučení). 2022–2026: sportovní komise 7
zápisů (4/2023–2/2026), kulturní komise a pracovní skupina pro oslavy 100 let
povýšení Peček dohromady 9 jednání (pět společných zápisů je na pecky.cz
vystavených dvakrát pod oběma orgány, v datech jsou jednou), stavebně-dopravní
komise 4 (1/2024–9/2025). 2018–2022: sportovní komise 8 (12/2018–6/2022),
kulturní komise 10 (12/2018–8/2022; u 4 zápisů z let 2019–2020 je zveřejněn jen
program), stavební komise 10 (12/2018–3/2022) a jediný zveřejněný zápis Sboru pro
občanské záležitosti (13. 12. 2018); společná jednání sportovní a stavební komise
23. 5. a 27. 6. 2019 jsou jednou se dvěma odkazy na zápis. Sociální komise zápisy
z důvodu ochrany osobních údajů nezveřejňuje — přiznáno v calloutu. Deset zápisů
je skenů (OCR). `content/jednani.html`: filtr „Komise“, trvalé odkazy
`#sportovni-komise-…` atd., krátké shrnutí z textu zápisu u každého jednání,
u sportovní komise usnesení pro každou dotaci oddílu zvlášť (hlasování včetně jmen
zdržení). `content/lide.html`: docházka členů komisí u jejich vazeb (jen ze zápisů,
které je jmenují; zápisy 2018–2022 se k dnešním vazbám nepočítají).
`content/telocvicna.html`: nová tabulka „Tělocvična v komisích rady města
(2019–2026)“ — 4 řádky z let 2025–2026 a 6 z let 2019–2022 (studie tělocvičny,
odhad cca 100 mil. Kč, hlasování stavební komise 8. 4. 2019). Nový skript
`jednani/scripts/komise-check.py` a skill `DoPecek-komise-check` (zapojen do
`DoPecek-update`), postup v `jednani/README.md` → „Zápisy komisí RM“.
Zjištěné rozpory se složením v Lidech (Metelák, Vodička, Katrnoška ve stavební
komisi; Šátková na webu chybí) jsou popsané v README a neopravené. Kalendář
a Domů komise zatím nezahrnují. `python3 scripts/build.py` bez chyby.

30. září 2026, večer (Kalendář, na žádost uživatele — kontrola akcí
je teď součástí týdenní kontroly Kalendáře i kontroly sociálních sítí).
Postup `kalendar/automation-plakat-akce.md` prošel Facebook Události
všech facebookových zdrojů a nejnovější příspěvky hlavních pořadatelů.
Do `kalendar/akce.json` přibylo: Slavnostní otevření dětského hřiště
(4. 10., 14:00, Centrální park; plakát sdílel KS Pečky, pořadatel Město
Pečky), Namaluj si akvarel na textil s Frantou Hálou (knihovna, 3. 10.),
Průvod sokolských světel (TJ Sokol, 8. 10.) a nový pondělní kroužek
Dětská jóga — zvířátková (Vzdělávací centrum, 34 termínů od 5. 10. 2026).
Kino pro děti 4. 10. má v názvu „ZRUŠENO" podle příspěvku KS Pečky
(zrušení potvrzeno jen z úvodu příspěvku), Slavnost v parku 3. 10. dostala
druhý doklad z Facebook Události. Vynechány Slavnosti podzimu a moštování
(Poděbrady). Kalendář synchronizován do Google automaticky (36 nových
událostí, 1 upravená). `python3 scripts/build.py` bez chyby.

30. září 2026 (týdenní kontrola sociálních sítí, skill
`DoPecek-socialni-site-check`). Projito všech 35 účtů v Claude in
Chrome. Facebook: počet z „sledující (N)", datum z nejvyššího
`creation_time` (u FB skupiny Máme rádi Pečky až po přepnutí na
chronologické řazení — bez něj skript vrátil starší 11. 9.). YouTube:
95 odběratelů, poslední video z playlistu Zasedání ZM (ZM 6/2026,
17. 9., beze změny). Instagram se načítal pomalu a část požadavků vracela
429, proto počty z meta popisu profilu a data z `<time datetime>`
dlaždic 1–4 (u `nase_pecky` i `peckynext` byly první 3 dlaždice
připíchnuté, nejnovější až dlaždice 4 = 29. 9.). Změny počtů:
Instagram NAŠE PEČKY 114 → 117, Instagram Pečky NEXT 139 → 141, Pečky
srdcem 101 → 102, FB skupina NAŠE PEČKY - komunita 518 → 519,
streetpeopleofpecky 1 214 → 1 213. Nová aktivita 29. 9. u 12 účtů a 30. 9.
u TJ Sokol Pečky; ostatní beze změny. Promítnuto i do Volby 2026 (8
překrývajících se odkazů). Instagram Nejen kavárna u Radu (8. 7.) a
ostatní neaktivní účty beze změny. `python3 scripts/build.py` bez chyby.

29. září 2026, odpoledne (starý web města, na žádost uživatele). Stránky
se zápisy výborů na pecky.as4u.cz porovnány s novým pecky.cz: tři zápisy
jsou jen na starém webu — FV 23. 11. 2023, KV 21. 5. 2025 a KV 19. 11. 2025
(na první a třetí se odkazovaly jiné zápisy jako na nezveřejněné). Stažené
do `jednani/Data/`, vytěžené do `jednani/vybory.json` (48 jednání),
promítnuté do Tělocvičny (nový řádek 23. 11. 2023) a Kalendáře, který se
poprvé synchronizoval do Google automaticky přímo z generátoru (3 nové
události). `jednani/scripts/vybory-check.py` nově kontroluje i starý web.
`python3 scripts/build.py` proběhl bez chyby.

29. září 2026 (jednání výborů zastupitelstva, na žádost uživatele krok
po kroku. Staženo a ručně vytěženo všech 45 zápisů finančního (11/2018–
6/2026) a kontrolního výboru (3/2020–6/2026) z pecky.cz do nového
`jednani/vybory.json` — účast všech členů, hosté, program, 75 usnesení
a doporučení doslova i s výsledkem hlasování (u starších zápisů často
chybí, přiznáno). 14 skenů čteno přes OCR, sporná místa ověřena proti
obrázku; dva zápisy mají na webu chybné datum v názvu souboru. Sekce
Jednání: filtr Finanční/Kontrolní výbor, trvalé odkazy, u bodů Rady/ZM
„Zápis/Zpráva z jednání výboru“ výčet jednání výboru od minulého
zasedání. Lidé: složení výborů 2022–2026 i 2018–2022 (nová osoba
Ing. Ladislav Zindr, na pokyn uživatele sloučeny dva záznamy Jany
Sladké), u členů počty účasti. Tělocvična: nová tabulka o financování
a úvěru (2022–2026). Pozemky: zjištění KV k parc. 1449/118. Kalendář:
kategorie `vybor`. Domů: poslední zápis každého výboru. Nový skill
`DoPecek-vybory-check` a skript `jednani/scripts/vybory-check.py`,
zařazeno do týdenní kontroly. Synchronizace Google Kalendáře v tomto
běhu nespuštěna. `python3 scripts/build.py` proběhl bez chyby.)

28. září 2026 (kontrola sociálních sítí, spuštěno ručně přes skill
`DoPecek-socialni-site-check`. Seznam v O webu → Sociální sítě má
nově 35 účtů (skill i `o-webu/automation-socialni-site.md` pořád mluví
o 14/15 — seznam se rozrostl 25. 9. se zdroji Kalendáře); zkontrolovány
všechny přes Claude in Chrome. Počet se změnil u 22 účtů, nová aktivita
u 18 z 28 účtů, které datum už měly, a u 7 dosud nedatovaných účtů
(Máme rádi Pečky, PEČKY město v Polabí, Pečecká desítka, NAŠE PEČKY -
komunita, AFK Pečky na Facebooku i Instagramu, Studio Anet) datum
poprvé doplněno. Instagram čten novým postupem přes `<time datetime>`
jednotlivých příspěvků (dlaždice 1–5, u připíchnutých 1–6): u
`nase_pecky` i `peckynext` byly dlaždice 1–3 připíchnuté a staré,
skutečně nejnovější příspěvek (27. 9.) až na dlaždici 4 — přesně chyták,
před kterým postup varuje. Facebook dál přes `creation_time`; dvě
nečekané hodnoty (Městská knihovna 27. 9., Pečecká desítka 7. 4.)
ověřeny i vizuálně na stránce. YouTube beze změny (95 odběratelů,
poslední video ZM 6/2026 17. 9.). Seznam znovu seřazen sestupně podle
počtu — nově přidané účty byly připojené na konec mimo pořadí.
Promítnuto i do odkazů na `/volby/2026/` (u Instagramu Pečky NEXT tam
datum dřív zaostávalo za O webu) a na žádost uživatele tam přibyl
Instagram NAŠE PEČKY — překrývajících se odkazů je teď 8. Opraven
i postup `o-webu/automation-socialni-site.md`: místo pevného výčtu 15
účtů odkazuje na aktuální stav `content/owebu.html` (s příkazem na
spočítání), výčet pro Volby 2026 rozšířen na 8. `python3 scripts/build.py`
proběhl bez chyby.)

24. září 2026 (kontrola jednání, spuštěno ručně přes skill
`DoPecek-jednani-check`. **Rada 34/2026 (21. 9. 2026)** dřív jen
s Pozvánkou, teď doplněn kompletní zápis a usnesení: 11 usnesení
(UR-300 až UR-310), plná agenda 19 bodů vč. předkladatelů a délky
projednávání (bod 3 „Aktuální informace vedení města" nejdelší, 59 min),
jmenovitá prezence 6 z 7 na začátku a průběžný příchod Ing. Petra
Dürra v 15:26. Bod 14 (krátkodobé užití pozemku parc. č. 1018, Park
pod vodojemem, žádost NAŠE PEČKY + PEČKY NEXT) hlasováním **nebyl
přijat** (1 pro, 4 proti, 2 zdržel se) — jde navíc o pronájem, ne
o prodej/nákup, takže mimo rozsah sekce Pozemky (Pozemky jen
zkontrolovány, beze změny). Na webu zatím žádné jednání nad rámec
Rady 34 (archiv beze změny 290 jednání). **Tělocvična:** bod 3 stejného
zápisu přidává dva nové detaily — čeká se nově i na vyjádření
geotechnika (dřív jen právní kancelář) a je naplánovaná schůzka se
zástupcem právní kanceláře; obsah ani termín schůzky zápis neuvádí,
žádné stanovisko pořád není k dispozici, rozpočet/cena/harmonogram se
nezmiňují — viz `telocvicna/README.md` → „Doplněno 24. 9. 2026".
**YouTube** (krok 6): video k ZM 3/2026 (25. 5. 2026) v playlistu
„Zasedání ZM" (32 videí) nadále chybí, žádná jiná mezera. **Časové
značky videa** (krok 7): beze změny, žádná nová mezera u jednání
s zápisem i videem zároveň — historický dluh u ZM 2022–2024 a ZM
1/2025 trvá (mimo rozsah, kapitoly v popisku tam nejsou vůbec).
Opraveny statické souhrny `pecky-jednani.json` → `meta`
(2 786 → 2 797 usnesení, `agenda_items_count` beze změny). Kalendář
přegenerován (`update-kalendar.py`, 3651 událostí) a synchronizován do
Google kalendáře (`sync-google.py`, klíč `.google-calendar-api-key.json`
k dispozici). Docházka přepočítána (`absence.py`) — stejný známý rozdíl
+1 u Rady 2022–2026 (vadný zápis RM 24/2024), žádný nový nevysvětlený
rozdíl. `python3 scripts/build.py` proběhl bez chyby, ověřeno na
`/jednani/` (počet usnesení v perexu 2 797, detail Rady 34 se správnými
badge SCHVÁLENO/ULOŽENO u bodů s usnesením, bez badge u zamítnutého
bodu 14) a na `/telocvicna/`.)

22. září 2026 (Kalendář propojený s Google Calendarem, zadal uživatel. Veřejný kalendář „Co se děje v Pečkách" teď plní nový skript `kalendar/scripts/sync-google.py`: čte hotový `kalendar/udalosti.json` a přes Google Calendar API doplní, co je nové, přepíše, co se změnilo, a smaže, co ze zdroje zmizelo. Přístup drží servisní účet, kterému uživatel kalendář nasdílel s právem „Provádět změny v událostech"; klíč `.google-calendar-api-key.json` leží v kořeni repa, je v `.gitignore` a do gitu nikdy nešel — ověřeno před prvním commitem. Běh je idempotentní: ID události v Googlu je `sha1` ze `source_ref`, takže opakované spuštění nic nezduplikuje, a skript sahá jen na události, které sám založil. První plný běh nahrál 1317 událostí a trval kolem 15 minut (~0,75 s na zápis, Google zápisy na jeden kalendář škrtí); kontrolní běh po něm hlásí 0 založit / 0 upravit / 0 smazat. Zdroj se během nahrávání změnil z 1312 na 1317 událostí, protože mezitím přibylo pět akcí — poslední průchod si jich všiml sám a doplnil je, což je přesně to, kvůli čemu je běh idempotentní. Repozitář tím získal **první externí závislost** (`google-api-python-client` + `google-auth`); ostatní skripty dál jedou na standardní knihovně a bez ní fungují dál, spadne jen tenhle. Synchronizace je zapsaná jako povinné pokračování do dvou automatizací — `kalendar/automation-plakat-akce.md` krok 6 a `jednani/automation-kontrola-usneseni-cz.md` krok 8b — ale podmíněně: chybí-li klíč, běh ji vynechá, pokračuje dál a napíše do shrnutí, že Google čeká na ruční spuštění. Bez toho by denní cloudová kontrola na chybějícím klíči spadla. Klíč do GitHub Actions zatím vědomě nešel, synchronizaci spouští uživatel ručně. Součástí téhož commitu jsou i změny, které do repa přibyly během dne: šest nových akcí v `kalendar/akce.json`, nový zdroj NAŠE PEČKY v seznamu pod mřížkou, přepsaný perex `/kalendar/` s odkazem na odběr kalendáře a emoji u položky Kalendář v patičkové navigaci.)

19. září 2026 (kontrola sociálních sítí, spuštěno ručně přes skill
`DoPecek-socialni-site-check`. Projito všech 15 odkazů přes
Claude in Chrome — počet sledujících a `creation_time` ze `<script>`
dat stránky, viz `o-webu/automation-socialni-site.md`. Počet
sledujících se změnil u 5 účtů: Pečky NEXT FB 307 → 308, Pečky
Pečákům 245 → 246, ODS a nezávislí 228 → 232, Instagram Pečky NEXT
130 → 131, Pečky srdcem 86 → 87. Nová aktivita u 8 účtů: Město Pečky
(18. 9.), NAŠE PEČKY (19. 9.), Alena Švejnohová (18. 9.), Pečky NEXT
FB (19. 9.), ODS a nezávislí (18. 9.), TJ Sokol Pečky (17. 9.),
YouTube Město Pečky (17. 9. — záznam Zastupitelstva 6/2026 konečně
zveřejněn na kanálu), FB skupina Lidé pro Pečky s podporou SPD
(19. 9.). **Zjištěna a opravena chyba v běhu 16. 9. 2026:** ten měl
u 5 účtů (Pečky-Virtuálně, Kulturní středisko, Městská knihovna,
Pečky Pečákům, Pečky srdcem) zapsané datum posledního příspěvku
shodné s datem kontroly napříč skoro všemi facebookovými účty
najednou — nápadná shoda, kterou dnešní ověření (`creation_time`
skript i vizuální kontrola stránky) nepotvrdilo: skutečná poslední
vlastní aktivita byla starší, 4.–14. 9. 2026, teď opravena na ověřené
datum. Beze změny zůstávají Facebook Město Pečky (2,9 tis.), Pečky-
Virtuálně (1,4 tis.), Instagram streetpeopleofpecky (1 216, datum
22. 8. trvá — Instagram od 2. 9. 2026 neumožňuje spolehlivě přečíst
datum z `img[alt]`, jen počet sledujících), Kulturní středisko (993),
Alena Švejnohová (956), Městská knihovna (483), TJ Sokol Pečky (224),
YouTube Město Pečky (95 odběratelů), FB skupina Lidé pro Pečky
s podporou SPD (40 členů). Překrývajících se 7 odkazů promítnuto
i do `/volby/2026/`. `python3 scripts/build.py` proběhl bez chyby,
ověřeno v prohlížeči na `/o-webu/` a `/volby/2026/`.)

16. září 2026 (týdenní kontrola zdrojů, spuštěno ručně přes nový
projektový skill `DoPecek-update` — nahrazuje starší
`pecky-online-daily-update`, který žil jen v datech appky Claude
(naplánovaná úloha), ne v repu; nový orchestrátor + dílčí skilly pro
Jednání/Noviny/Zakázky/Smlouvy/Tělocvičnu/sociální sítě žijí
v `.claude/skills/` (needituje se, celé v `.gitignore`). **Jednání:**
beze změny — Rada 33/2026 (14. 9.) a Zastupitelstvo 6/2026 (16. 9.,
dnes) nadále jen s Pozvánkou; YouTube i video_ts u nedávných jednání
v pořádku, historický dluh video_ts u 22 starších zastupitelstev
(2022–2025, žádná kapitola u žádného bodu) přetrvává — mimo rozsah
týdenní kontroly, k řešení jako samostatný úkol. **Tělocvična:**
zkontrolováno, beze změny — dnešní ZM 6/2026 má bod „Informace
o stavební akci“ na programu, zápis zatím nevyšel. **Smlouvy:**
zkontrolováno, beze změny — žádný nový podpis od WEBER HYDRAULIK
(7. 9.); pokračuje nevysvětlený úbytek v souhrnných číslech (skupina
182 → 181 smluv), čísla na stránce záměrně ponechána. **Zakázky:**
zkontrolováno, beze změny — 214 výsledků na Hlídači stejně jako 13. 9.,
žádné nové ID. **Pečecké noviny:** vydání 9/2026 doplněno do archivu
(206. vydání, 3160 stran) — nalezeno rovnou na archivním rozcestníku
pecky.cz, opraveny i 2 zastaralé počty v poznámkách pod starším
archivem. **O webu + Volby 2026:** zkontrolováno všech 15 sociálních
sítí, počty sledujících se změnily u 5 účtů, nová aktivita dnes u 12
z 15 (mj. Pečky-Virtuálně po 12 dnech ticha); opravena chyba v datu
posledního videa u YouTube kanálu Město Pečky — četlo se ze záložky
„Videa“ (zavádějící, viz `o-webu/automation-socialni-site.md“), teď ze
správného zdroje. `python3 scripts/build.py` proběhl bez chyby — 15
stránek + 1 neprolinkovaná podstránka, validace OK.)

15. září 2026 (týdenní kontrola zdrojů, spuštěno ručně přes skill
`pecky-online-daily-update` — pozn.: soubor skillu ještě mluví o „denní“
kontrole a režimu `denně`, ale repozitář (`README.md` → „Stav sekcí“,
`CLAUDE.md`) od 5. 9. 2026 běží na týdenním rytmu; podle vlastního
pravidla skillu platí repozitář, nesoulad k opravě v souboru skillu.
**Jednání:** beze změny — výpis na usneseni.cz (stav k 15. 9. 2026
15:55) identický se včerejškem, Rada 33/2026 (14. 9.) a Zastupitelstvo
6/2026 (16. 9.) nadále jen s Pozvánkou; YouTube playlist „Zasedání ZM“
beze změny (32 videí), známé mezery (video k reálnému ZM 3/2026
z 25. 5. 2026, video_ts u bodů 8–9 ZM 2/2026) trvají. **Tělocvična**
a **Pozemky:** zkontrolováno, beze změny — žádné nové jednání/usnesení
k vytěžení. **Smlouvy:** beze změny — Hlídač státu MCP potvrzuje přesně
stejná čísla jako 14. 9. (skupina 152 smluv / 95 486 533,66 Kč, úřad
47 / 33 473 888,05 Kč, nejnovější podpis nadále 7. 9. 2026). **Zakázky:**
beze změny — 176 unikátních ID formátu `P##V########` odpovídá přesně
baseline z 13. 9. Při té příležitosti průchod rozšířen na všech 5 stránek
výpisu (dřív se kontrolovaly 4) — objevilo se 18 dalších ID, ale všechna
mimo sledovaný formát (starší číselné/`Z`-prefixové položky z registru
před rokem 2016, nebo fulltextový šum jiných obcí jako u P22V00000346);
baseline soubor `pecky-zakazky-ids.json` proto zůstává nedotčen, jde jen
o potvrzení, že sledovaný formát je kompletní. **Pečecké noviny:**
beze změny — archiv na pecky.cz stále končí 7–8/2026. **O webu + Volby
2026:** zkontrolováno všech 15 sociálních sítí, viz řádky v tabulce
„Stav sekcí“ výše pro čísla; na úřední desce pecky.cz nic nového
k volbám od 10. 9. `python3 scripts/build.py` proběhl bez chyby —
15 stránek + 1 neprolinkovaná podstránka, validace OK.)

14. září 2026 (na žádost uživatele prohledána nová dávka Pečeckých
novin 2012–2015 (44 vydání) na zmínky relevantní pro sekci Tělocvična
— klíčová slova tělocvičn/kolaudac/pilot/základ/kuchyň/vývařovn/statik.
Většina zásahů byl falešný poplach, ale osm výtisků z let 2014–2016
vyplnilo mezeru v tabulce „Historie projektu“ mezi řádky 1. 9. 2008 a
červen 2016: PN 9/2014 (titulní článek o čekání na dotaci, tehdejší
odhad rozpočtu 78 mil. Kč), PN 10–11/2014 (Rada jedná s Ateliérem A11
o cenových návrzích a vybírá zpracovatele PD), **PN 4/2015 — nezávislé
potvrzení roku i zpracovatele (Ateliér A11) z tvrzení Aleny Švejnohové
o „dokumentaci z roku 2015“**, byť ne konkrétního údaje o délce pilot
(8,5 m) ani „kolaudačního“ charakteru dokumentu, PN 11/2015 (stavba
ještě neskončila) a PN 8/2016 („Vývařovna finišuje“). Promítnuto do
`content/telocvicna.html`: šest nových řádků tabulky, upravený úvodní
odstavec a gap-callout u „Historie projektu“, upravený první callout
v „Otevřené otázky“. Detaily v `telocvicna/README.md`.)

14. září 2026 (automatická kontrola usneseni.cz. **Jednání:** beze změny
— výpis na usneseni.cz (stav k 14. 9. 2026 08:26) ukazuje přesně to, co
už archiv má: **Zastupitelstvo 6/2026 (16. 9.)** a **Rada 33/2026
(14. 9.)** nadále jen s Pozvánkou, **Rada 32/2026 (7. 9.)** kompletní
od 10. 9. Žádné nové jednání, u žádného staršího nepřibyl zápis ani
usnesení; `pecky-jednani.json` nedotčen — archiv drží **289 jednání,
2 767 usnesení**. Playlist „Zasedání ZM" má 32 položek, beze změny proti
13. 9.: jediná novinka zůstává naplánovaný živý přenos **ZM 6/2026
(16. 9. 2026, 16:30)**, který se do `links.youtube` **nezapisuje** —
postup (krok 6) pracuje jen s jednáními v minulosti a odkaz se doplní
po zveřejnění záznamu. **Video k ZM 3/2026 z 25. 5. 2026 na kanálu
stále chybí**, známá mezera trvá. Časové značky bodů (`video_ts`)
prověřeny u všech zastupitelstev od ZM 2/2025: jediné chybějící jsou
„Volba pracovních komisí" (vlastní kapitolu v popisku nikdy nemá), body
8 a 9 u ZM 2/2026 a celé ZM 3/2026 bez videa — vše ověřené mezery, nic
k doplnění. **Tělocvična:** zkontrolováno, beze změny — nepřibylo
jednání, jehož program nebo usnesení by se stavby týkaly; bod
„Informace o stavební akci Dostavba učeben a tělocvičny v ZŠ Pečky"
z programu ZM 6/2026 je v sekci podchycen už od 10. 9. **Pozemky:**
žádné nové usnesení k prodeji/nákupu pozemku, `update-pozemky.py`
nespouštěn. Web přegenerován kontrolně (`scripts/build.py`), výstup
identický. Změněn jen tento changelog a datum kontroly u Jednání
a Tělocvičny v tabulce „Stav sekcí".)

13. září 2026 (týdenní kontrola zdrojů. **Jednání:** na usneseni.cz
přibylo jedno nové jednání — **Rada 33/2026 (14. 9. 2026)**, zatím jen
s Pozvánkou; zaznamenáno s programem o 9 bodech z pozvánkového PDF (mj.
Smlouva o zřízení práva stavby – kolárna u ČD, změna termínu plnění
usnesení UR-265-29/26 a souhlas s vyřazením nepotřebného DHM ZŠ Pečky).
U žádného staršího jednání nepřibyl zápis ani usnesení — Rada 32/2026
byla doplněná už 10. 9., Zastupitelstvo 6/2026 (16. 9.) má nadále jen
Pozvánku. Archiv má nově **289 jednání, 2 767 usnesení, 4 123 bodů
programu**. `jednani/absence.json` přepočítán, beze změny (nové jednání
zatím nemá prezenci). Playlist „Zasedání ZM" má 32 položek — proti
minulému běhu přibyl jen naplánovaný přenos ZM 6/2026 (16. 9. 2026),
žádný nový záznam; **video k ZM 3/2026 z 25. 5. 2026 na kanálu stále
chybí**, známá mezera trvá. Časové značky bodů (`video_ts`)
zkontrolovány — jediné nedoplněné jsou body 8 a 9 u ZM 2/2026, kde je
ověřeno, že vlastní kapitolu v popisku videa nemají.
**Tělocvična:** zkontrolováno, beze změny — program Rady 33/2026 žádný
bod ke stavbě, pilotám, statice ani dodatkům ke SoD neobsahuje (ověřeno
i u UR-265-29/26, na které se jeden bod odvolává: jde o oplocení
dětského hřiště na sídlišti, ne o tělocvičnu). **Pozemky:** nové
usnesení k prodeji/nákupu pozemku nepřibylo, `update-pozemky.py`
nespouštěn. **Pečecké noviny:** archiv pecky.cz nadále končí číslem
7–8/2026, zářijové vydání ještě nevyšlo. **Smlouvy:** konektor Hlídače
státu vrací **přesně stejná čísla jako 9. 9.** — skupina 152 smluv /
95 486 534 Kč, úřad 47 / 33 473 888 Kč, nejnovější podpis nadále
7. 9. 2026. Žádná nová smlouva, tabulky ani souhrny nedotčeny;
**nevysvětlený propad z 30. 8.–2. 9. (skupina 182 → 150) zůstává
nedorovnaný** a čísla v sekci jsou pošesté ponechána beze změny —
k rozhodnutí uživatele. **Zakázky:** diff proti
`zakazky/pecky-zakazky-ids.json` — **176 ID, 1 nové, 0 zmizelých**.
Nové ID `P22V00000346` je ale **fulltextový šum**: jde o zakázku
„Novostavba silnice III. třídy Nová Průběžná v obci **Zdiby** – PD"
zadavatele Středočeský kraj, s Pečkami nesouvisí. Do kontrolního snímku
zapsáno (aby se příště znovu nehlásilo), do tabulky „Nejnovější zakázky"
**ne**. Při té příležitosti zjištěno, že vyhledávání `Q=00239607` je
fulltext, ne filtr podle zadavatele — dopsáno jako pravidlo do
`zakazky/README.md` i do `sources.json`. Hlídač dnes hlásí 214 výsledků
celkem (dřív 193) při 176 unikátních ID. **Volby 2026:** na úřední desce
pecky.cz přibyly dva volební dokumenty, oba vyvěšené 10. 9. 2026 —
„Svolání prvního zasedání OVK" a „Školení k zásadám hlasování". Oba se
týkají okrskových volebních komisí, ne voličů; na stránku proto
nepromítnuty, jen hlášeny. **Sociální sítě (O webu + Volby 2026):**
zkontrolováno všech 15 účtů. Počty se změnily u 8: Alena Švejnohová
946 → 955, Kulturní středisko 992 → 993, Městská knihovna 482 → 483,
Pečky Pečákům 238 → 245, TJ Sokol Pečky 221 → 223, ODS a nezávislí
Pečky 217 → 221, Pečky srdcem 73 → 78, Instagram streetpeopleofpecky
1 218 → 1 216. Nová aktivita u 8 účtů: Město Pečky (13. 9.), NAŠE PEČKY
(12. 9.), Alena Švejnohová (13. 9.), Kulturní středisko (31. 8. →
10. 9.), Pečky NEXT FB (12. 9.), Pečky Pečákům (10. 9.), ODS a nezávislí
Pečky (13. 9.) a Pečky srdcem (28. 8. → 10. 9.). Měsíc před volbami jsou
tedy aktivní všechna volební uskupení kromě FB skupiny Lidé pro Pečky
s podporou SPD (nadále 27. 8. 2026). **Nová technická překážka
a její obejití:** Facebook od tohoto běhu nevykresluje datum příspěvku
ani jako zamíchané `<span>` znaky — značka je prázdný `<span>` doplněný
`<template>`, takže dosavadní postup (čtení znaků podle pozice na
obrazovce) vracel prázdno. Spolehlivě jde datum přečíst z
`creation_time`/`publish_time` ve `<script>` datech stránky; postup
ověřen proti relativnímu tvaru („7 h" u Města Pečky = 13. 9. 07:53)
a zapsán do `o-webu/automation-socialni-site.md`. U obou instagramových
účtů aktualizován jen počet sledujících — mezera v čtení data
posledního příspěvku (popsaná 2. 9.) **trvá**. `python3
scripts/build.py` proběhl bez chyby — 15 stránek + 1 neprolinkovaná
podstránka, validace OK. Vizuální kontrola na lokálním serveru v tomto
automatickém běhu neproběhla, nahradila ji strojová kontrola
vygenerovaných stránek.)

10. září 2026 (automatická kontrola usneseni.cz. **Jednání:** Rada
32/2026 (7. 9. 2026) doplněna o zápis a 12 usnesení (UR-282 až UR-293)
včetně prezence, průběžných příchodů/odchodů a délek jednotlivých bodů;
nově přibylo **Zastupitelstvo 6/2026 (16. 9. 2026)** zatím jen
s Pozvánkou — 23bodový program vytažen z PDF pozvánky. Archiv teď 288
jednání a 2 767 usnesení. Přepočítána `jednani/absence.json`. Playlist
„Zasedání ZM" — přibyl naplánovaný přenos ZM 6/2026 (16. 9. 2026), do
archivu zatím nezapsán (jednání ještě neproběhlo); **video k ZM 3/2026
z 25. 5. 2026 na kanálu stále chybí**, známá mezera trvá. Časové značky
bodů (`video_ts`) zkontrolovány — u ZM 2/2026 ověřeno v popisku videa,
že body 8 a 9 vlastní kapitolu nemají, takže tam nejde o mezeru.
**Tělocvična:** ze zápisu RM 32/2026 doplněny dvě věci — město přizvalo
externího pracovníka na sanace budov a připravuje vyjádření právní
kanceláře k dalšímu postupu; rozpočtová opatření č. 9/2026 zvyšují
letošní výdajovou položku stavby o 10 mil. Kč, podle důvodové zprávy ale
jako „předpoklad plateb v letošním roce", ne jako nově vyčíslené
vícenáklady (UR-288-32/26, 4 pro – 1 zdržel se; rozhodne ZM 16. 9.).
Přidán callout k programu ZM 6/2026, kde má stavba samostatný bod.
**Pozemky:** `update-pozemky.py` přegenerován, beze změny — obě nové
darovací smlouvy s General Property X (UR-291, UR-292) jsou bezúplatné
převody, které tabulky Nákup/Prodej nesledují.)

9. září 2026 (týdenní kontrola zdrojů. **Jednání:** na usneseni.cz nic
nového — Rada 32/2026 (7. 9. 2026) má nadále jen Pozvánku, zápis ani
usnesení zveřejněné nejsou; archiv beze změny (287 jednání, 2 755
usnesení). Playlist „Zasedání ZM" beze změny (31 videí, nejnovější
26. 8. 2026) — **video k ZM 3/2026 z 25. 5. 2026 na kanálu stále
chybí**, známá mezera trvá. Časové značky bodů (`video_ts`)
zkontrolovány, žádné jednání se zápisem i videem nezůstalo nedotažené.
**Tělocvična:** zkontrolováno, beze změny — v programu Rady 32/2026
(17 bodů z pozvánky) není žádný bod k dostavbě učeben a tělocvičny
ani k pilotám/statice; nový zápis, který by šlo vytěžit, nepřibyl.
**Pečecké noviny:** archiv pecky.cz nadále končí číslem 7–8/2026,
zářijové vydání ještě nevyšlo. **Zakázky:** diff proti
`zakazky/pecky-zakazky-ids.json` — 175 ID, 0 nových, 0 zmizelých,
soubor nedotčen. **Smlouvy:** konektor Hlídače státu vrátil **2 nové
smlouvy**, obě doplněny do tabulky „Nejnovější smlouvy" v
`content/smlouvy.html`: „Darovací smlouva — Město Pečky — zařízení
vyprošťovací hydraulické WEBER HYDRAULIK SP 49" (HZS Středočeského
kraje, podpis 7. 9. 2026, 642 510 Kč — přímo úřadu) a „S-4189/ŘDP/2026
— veřejnoprávní smlouva o poskytnutí dotace na bezplatné školní
stravování 2026/2027" (Středočeský kraj → ZŠ Pečky, podpis 31. 8. 2026,
298 960 Kč). Do tabulky „Největší smlouvy" ani jedna nepatří (nejmenší
tamní položka je 2,34 mil. Kč). Souhrny konektoru vzrostly **přesně
o tyto dvě smlouvy**: skupina 150 → 152 smluv a 94 545 064 →
95 486 534 Kč, úřad 46 → 47 a 32 831 378 → 33 473 888 Kč. To je poprvé
od 30. 8. pohyb nahoru a je beze zbytku vysvětlený — **nevysvětlený
zůstává starší propad** (16. 8.: skupina 182 / 102,4 mil., úřad 47 /
33,1 mil.), který se tímto nedorovnal. Souhrnná čísla v subject-boxu
a calloutu sekce Smlouvy proto **popáté ponechána beze změny** —
k rozhodnutí uživatele. **Volby 2026:** na úřední desce pecky.cz nic
nového k volbám — nejnovější volební dokument je nadále „Informace
o počtu a sídlech volebních okrsků" z 25. 8. 2026; nejnovější položka
desky vůbec je dopravní značení ze 7. 9. 2026. **Sociální sítě
(O webu + Volby 2026):** zkontrolováno všech 15 účtů (seznam v
`o-webu/automation-socialni-site.md` mluví o 14 — od 4. 9. 2026 přibyl
TJ Sokol Pečky, **nesoulad k opravě v automation dokumentu**). Změnily
se počty u 8 účtů: Alena Švejnohová 942 → 946, Městská knihovna
483 → 482, Pečky NEXT (FB) 291 → 306, ODS a nezávislí Pečky 213 → 217,
Instagram Pečky NEXT 120 → 128, Pečky srdcem 72 → 73, FB skupina Lidé
pro Pečky s podporou SPD 39 → 40 členů, Instagram streetpeopleofpecky
1 219 → 1 218. Nová aktivita u 8 účtů: Město Pečky (8. 9.),
Pečky-Virtuálně (4. 9.), NAŠE PEČKY (8. 9.), Alena Švejnohová (7. 9.),
Městská knihovna (8. 9.), Pečky NEXT FB (6. 9.), TJ Sokol Pečky (8. 9.)
a ODS a nezávislí Pečky (dnes 9. 9.). Nejvýraznější změna:
**Pečky Pečákům po třech měsících ticha zveřejnily 8. 9. vlastní
příspěvek** (5. 6. → 8. 9. 2026) — měsíc před volbami; ověřeno, že jde
o vlastní datum stránky, ne o datum sdíleného obsahu. U obou
instagramových účtů aktualizován jen počet sledujících — mezera
v čtení data posledního příspěvku (popsaná 2. 9. v
`o-webu/automation-socialni-site.md`) **trvá**. Datumy čteny
z absolutního tvaru, u relativních („16 h", „51 m") přepočteno vůči
9. 9. 2026 08:53. `python3 scripts/build.py` proběhl bez chyby —
15 stránek, validace OK. Vizuální kontrola na lokálním serveru v tomto
automatickém běhu neproběhla, nahradila ji strojová kontrola
vygenerovaných stránek.)

8. září 2026 (na žádost uživatele doplněno pravidlo do týdenní rutiny:
**bod jednání týkající se stavby tělocvičny musí aktualizovat i sekci
Tělocvična**, ne jen sekci Jednání, a **každý běh musí jmenovitě
vyreportovat, co změnil**. Zapsáno na čtyři místa: nový krok 9
„Tělocvična (pokud relevantní)" v `jednani/automation-kontrola-usneseni-cz.md`
(vč. seznamu hledaných formulací — nejen „tělocvična", ale i „Dostavba
učeben", „piloty", „statické zajištění", „Dodatek č. … k SoD" apod.;
následující kroky přečíslovány na 10 a 11, do kroku 11 přidán povinný
výpis změn); nová sekce „Pracovní postup: týdenní kontrola" v
`telocvicna/README.md` (kam který typ zjištění na stránce patří);
dvě nové odrážky v `CLAUDE.md` → „Konvence" (promítání bodů jednání do
věcně dotčených sekcí; povinný report změn). Režim sekce Tělocvična
v tabulce „Stav sekcí" změněn z `hlídat` na `týdně` — nově ji týdenní
rutina kontroluje sama, ne až na vyžádání; z legendy u režimu `hlídat`
proto odstraněn příklad „volby 2026". Obsah webu tato změna nemění,
jen postupy.)

5. září 2026 (na žádost uživatele překlopena automatická rutina z denní
na **týdenní** — běží v neděli večer, cron `0 18 * * 0` (fakticky
týdenní byla už dřív, jen se všude jmenovala „denní“). Sjednoceno
pojmenování: režim sekcí v tabulce „Stav sekcí“ i v legendě `denně` →
`týdně` (Jednání, O webu, Volby 2026, Pečecké noviny, Smlouvy,
Zakázky), přepsané postupy v `zakazky/README.md` (týdenní diff),
`smlouvy/README.md`, `o-webu/README.md`, `o-webu/automation-socialni-site.md`,
`volby/2026/README.md`, `jednani/automation-kontrola-usneseni-cz.md`
(nově upozorňuje, že za týden mohlo přibýt víc jednání najednou —
kontrolovat celé období od data v tabulce, ne jen poslední den)
a `telocvicna/README.md`. Na webu: `content/owebu.html` → sociální sítě
„aktualizuje se týdně“. Historické záznamy v tomto changelogu zmiňující
„denní kontrolu“ zůstávají beze změny — popisují běhy, které tak
skutečně proběhly.)

4. září 2026 (na žádost uživatele doplněn do `content/telocvicna.html`
obsah zápisu RM 31/2026 (Dodatek č. 1 ke smlouvě o dílo, viz zápis
usneseni.cz níže) — v době předchozích kontrol dostupný jen jako
pozvánka. Dodatek zahrnuje 13 změnových listů, mimo jiné „změny
související se statickým zajištěním stávajícího založení“ (piloty),
navyšuje cenu díla o 6 150 969 Kč bez DPH na 211,5 mil. Kč vč. DPH
(původně cca 205 mil.) — ale sám upozorňuje, že jde o vyúčtování už
uzavřených změn, ne odhad celkových nákladů na vyřešení pilot. Dopad
na harmonogram dodatek neřeší; radnice v něm výslovně uvádí, že jím
není dotčeno budoucí posouzení odpovědnosti zhotovitele/projektanta.
Promítnuto do stat-gridu, perexu, přepsaného řádku 31. 8. 2026
v tabulce „Zastavení stavby“ a nového callloutu v „Otevřené otázky“.
Detaily v `telocvicna/README.md`.)

4. září 2026 (automatická kontrola usneseni.cz. **Jednání:** Rada
31/2026 (31. 8. 2026) už má zveřejněný zápis, podepsaný zápis
i přijatá usnesení — doplněna do `jednani/pecky-jednani.json` v plném
rozsahu: 11 bodů programu s délkami a předkladateli, důvodové zprávy
u bodů 3–8, prezence 6/7 (Ing. Petr Dürr nepřítomen na začátku,
dorazil v 15:45), délka jednání 2h13min a 6 usnesení UR-276 až
UR-281-31/26. Věcně největší z nich: UR-277 — Dodatek č. 1 k SoD
„Dostavba učeben a tělocvičny v ZŠ Pečky“ (změnové listy ZL 01–13,
+6 150 969,14 Kč bez DPH na 174 765 820,14 Kč bez DPH, přijato 5-0-1).
Zároveň na webu přibylo nové jednání **Rada 32/2026 (7. 9. 2026)**,
zatím jen s Pozvánkou — zaznamenáno s programem o 17 bodech
z pozvánkového PDF (mj. tři smlouvy s General Property X s.r.o.
a termín/program zasedání ZM 16. 9. 2026). Archiv má nově 287 jednání,
2 755 usnesení, 4 091 bodů programu; číselná řada usnesení Rady 2026
je 1–281 bez děr. **YouTube (kroky 6 a 7):** playlist „Zasedání ZM"
beze změny (31 videí, nejnovější 26. 8. 2026) — video k ZM 3/2026
z 25. 5. 2026 na kanálu nadále chybí. Doplňovat časové značky nebylo
kde: jediná mezera v éře kapitol jsou body 8 a 9 u ZM 2/2026
(22. 4. 2026) a ověřeno přímo v popisku videa, že tyto dva body
kapitolu vůbec nedostaly — zůstávají tedy prázdné. Vizuální kontrola
na lokálním serveru v tomto automatickém běhu neproběhla, nahradila ji
strojová kontrola dat.)

4. září 2026 (na žádost uživatele znovu zkontrolovány Aktuality města
Pečky na `pecky.cz/default/default/21395_aktuality` — beze změny oproti
2. 9. 2026, nejnovější položka zůstává „Uzavírka ulice K. Havlíčka
Borovského“ z 3. 6. 2026. Ani po facebookovém vyjádření vedení města
tam samostatná zpráva o zastavení stavby zveřejněná není. Bulletka u
„Co přesně říká radnice“ v `content/telocvicna.html` aktualizována na
nové datum kontroly.)

4. září 2026 (na žádost uživatele přečten nový příspěvek na
`facebook.com/mestopecky` — první veřejné vyjádření samotného vedení
města k pozastavení stavby tělocvičny, zveřejněné 4. 9. 2026 v 0:20
(dosud mlčelo, viz kontroly Aktualit i Facebooku k 2. 9. 2026 v
předchozích záznamech). Potvrzuje technické jádro ze zápisu ZM a
upřesňuje: sanace pilot pod kuchyní byla plánovaná od začátku
zakládání stavby, ale bourací práce odhalily pochybnosti o kvalitě a
délce i STÁVAJÍCÍCH pilot; statik proto zpochybnil délku i dalších
pilot, ne jen původně kontrolovaných; město zvažuje sanaci základů,
nebo přeprojektování statiky celé stavby; dohoda se zhotovitelem o
pozastavení prací šetří náklady města. Na konkrétní tvrzení Aleny
Švejnohové z 2. 9. 2026 (rok 2015, jména Urban/Paluska, odepřené
podklady) ale vyjádření vůbec nereaguje. Promítnuto do
`content/telocvicna.html`: nový callout a odkaz v „Co přesně říká
radnice“, poznámka v obou calloutech „Otevřené otázky“, nový řádek
4. 9. 2026 v tabulce „Zastavení stavby“ (nad řádkem Švejnohové) a
opravené pasáže, které dřív (platně k 2. 9.) tvrdily, že radnice mlčí.
Detaily v `telocvicna/README.md`.)

3. září 2026 (denní kontrola zdrojů. **Jednání:** na usneseni.cz nic
nového — Rada 31/2026 (31. 8. 2026) má nadále jen Pozvánku, archiv beze
změny (286 jednání). Nově se „Zvukový záznam" objevil i u ZM 4/2026
(24. 6. 2026), nejen u ZM 5/2026 — pole se tedy doplňuje zpětně
i ke starším zasedáním; archiv ho neeviduje, zatím jen poznámka
v `sources.json`. Playlist „Zasedání ZM" beze změny (31 videí,
nejnovější ZM z 26. 8. 2026) — **video k ZM 3/2026 z 25. 5. 2026 na
kanálu stále chybí**, známá mezera trvá. Časové značky bodů (`video_ts`)
zkontrolovány, žádné jednání se zápisem i videem nezůstalo nedotažené.
**Pečecké noviny:** archiv pecky.cz nadále končí číslem 7–8/2026,
zářijové vydání ještě nevyšlo. **Zakázky:** diff proti
`zakazky/pecky-zakazky-ids.json` — 175 ID, 0 nových, 0 zmizelých,
soubor nedotčen. **Smlouvy:** konektor Hlídače státu v této relaci nebyl
k dispozici, čísla proto ověřena z veřejného webového vyhledávání Hlídače
smluv (`holding:00239607` a `ico:00239607` — stejné dva pohledy jako
u konektoru). Žádná nová smlouva (nejnovější podpis nadále 23. 7. 2026)
a **pokles se dál neprohluboval** — skupina 150 smluv / cca 95 mil. Kč,
úřad 46 / cca 33 mil. Kč, tedy přesně hodnoty naměřené 2. 9. Zároveň to
**vyvrací domněnku, že jde o chybu konektoru** — stejná snížená čísla
ukazuje i webové rozhraní Hlídače, takže úbytek 179 → 150 z 2. 9. je
skutečný stav zdroje. Čísla v sekci Smlouvy proto **počtvrté ponechána
beze změny** — k rozhodnutí uživatele. **Volby 2026:** na úřední desce
pecky.cz nic nového (nejnovější dokument je nadále zápis ze ZM 5/2026
vyvěšený 28. 8. 2026). **Sociální sítě (O webu + Volby 2026):**
zkontrolováno všech 14 účtů. Změnily se počty: Alena Švejnohová
933 → 942, streetpeopleofpecky 1 218 → 1 219, Instagram Pečky NEXT
119 → 120; ostatní beze změny. Nová aktivita u pěti účtů — Město Pečky
(2. 9.), Alena Švejnohová (2. 9.), NAŠE PEČKY a Pečky NEXT (oba dnes
3. 9.) a zejména **Pečky-Virtuálně, které po dvou měsících ticha
zveřejnily 2. 9. dva vlastní příspěvky** (26. 6. → 2. 9. 2026);
ověřeno, že jde o vlastní sdílení stránky, ne o datum sdíleného obsahu.
U obou instagramových účtů aktualizován jen počet sledujících — mezera
v čtení data posledního příspěvku (popsaná 2. 9. v
`o-webu/automation-socialni-site.md`) **trvá**, znovu ověřeno, že `alt`
u obrázků mřížky vrací popisek místo data a `time[datetime]` se
odhlášené relaci nevykreslí. **Technická překážka:** `scripts/build.py`
se v tomto běhu nepodařilo spustit — připojená složka odmítala číst
`scripts/build.py`, `assets/styles.css`, `templates/page.html`,
`assets/nav.html` i `assets/footer.html` s `Resource deadlock avoided`
(opakováno cca 20× během 2 minut, bez úspěchu). Zdrojové
`content/owebu.html` a `content/volby2026.html` jsou aktualizované
správně; do vygenerovaných `o-webu/index.html` a `volby/2026/index.html`
byly ty samé řetězce zapsány ručně, aby web nezůstal nekonzistentní.
**Doporučeno spustit `python3 scripts/build.py` ručně, až bude složka
čitelná** — výstup by měl být identický, ale ověřit to je na místě.)

2. září 2026 (na žádost uživatele prohledán `facebook.com/svejnohova`
— nalezen čerstvý veřejný příspěvek předsedkyně Kontrolního výboru
Aleny Švejnohové (v době kontroly ~13 minut starý): tvrdí, že vadná
dokumentace, podle níž byla zkolaudována kuchyň ZŠ a která posloužila
i jako podklad pro stavbu tělocvičny, je z roku 2015 — uváděla piloty
8,5 m, kontrolní zkoušky po poškození 3 pilot při bourání potvrdily
skutečnou délku jen 6,5–6,6 m. Jmenuje tehdejší vedení města (starosta
Milan Urban, místostarosta Milan Paluska — dnešní starosta) a popisuje,
že jí město jako předsedkyni výboru dokumenty nejprve odepřelo
(„Kontrolní výbor na ně nemá právo“), pak tvrdilo, že „ještě nejsou
dohledané“; vyzývá k trestnímu oznámení pro podezření z podvodu a
zmiňuje možný střet zájmů starosty Palusky. Promítnuto do
`content/telocvicna.html` jako důsledně odlišené, jednostranné tvrzení
volené zastupitelky pod jejím jménem — ne jako nezávisle ověřený závěr
(nový řádek „2015“ v tabulce „Historie projektu“, nový řádek „2. 9.
2026“ v tabulce „Zastavení stavby“, přepsané „Otevřené otázky“, přesná
čísla pilot doplněna k citaci radnice). Zároveň upřesněna dřívější
formulace „dokumentace sahá k 2008, ne 2015“ — obě data jsou reálná a
netýkají se stejného dokumentu (2008 = správní rozhodnutí o rozdělení
stavby na etapy, 2015 = dle Švejnohové kolaudační dokumentace kuchyně
s vadnými údaji o pilotách). Detaily v `telocvicna/README.md`.)

2. září 2026 (denní kontrola zdrojů. **Jednání:** na usneseni.cz nic
nového — Rada 31/2026 (31. 8. 2026) má nadále jen Pozvánku, archiv beze
změny (286 jednání). Nově web u ZM 5/2026 nabízí i „Zvukový záznam"
(dosud jen zápis a usnesení); archiv toto pole neeviduje, zatím jen
poznámka v `sources.json`. Playlist „Zasedání ZM" beze změny —
**video k ZM 3/2026 z 25. 5. 2026 na kanálu stále chybí**, známá mezera
trvá. Časové značky bodů (`video_ts`) zkontrolovány, žádné jednání se
zápisem i videem nezůstalo nedotažené. **Pečecké noviny:** archiv
pecky.cz nadále končí číslem 7–8/2026, zářijové vydání ještě nevyšlo.
**Zakázky:** diff proti `zakazky/pecky-zakazky-ids.json` — 175 ID, sada
shodná s baseline (ověřeno porovnáním SHA-256 seřazeného seznamu),
0 nových, 0 zmizelých, soubor nedotčen. **Smlouvy:** žádná nová smlouva
(nejnovější podpis nadále 23. 7. 2026), ale **nevysvětlený úbytek
záznamů u skupiny se prohloubil** — Hlídač státu teď vrací 150 smluv /
94 545 064 Kč místo 179 / 102 075 674 Kč z 30. 8. a 1. 9. (tedy −29
záznamů a −7,5 mil. Kč za dva dny), zatímco samotný úřad se drží na
46 / 32 831 378 Kč. Čísla v sekci Smlouvy proto **potřetí ponechána beze
změny**; dvojí pokles bez jediné nové smlouvy vypadá spíš na změnu
indexace skupiny na straně Hlídače než na skutečné stažení smluv
z registru — k rozhodnutí uživatele. **Volby 2026:** na úřední desce
pecky.cz nic nového k volbám (nejnovější dokument je zápis ze ZM 5/2026
z 28. 8. 2026). **Sociální sítě (O webu + Volby 2026):** zkontrolováno
všech 14 účtů. Změnily se počty: streetpeopleofpecky 1 220 → 1 218,
Pečky NEXT (FB) 290 → 291, ODS a nezávislí Pečky 210 → 213, Pečky NEXT
(Instagram) 118 → 119; ostatní beze změny. ODS a nezávislí Pečky má nový
příspěvek z dnešního dne (2. 9.). Při té příležitosti **opraveny tři
datumy poslední aktivity, které byly o den novější než skutečnost** —
Kulturní středisko 1. 9. → 31. 8., Pečky srdcem 29. 8. → 28. 8.,
FB skupina Lidé pro Pečky s podporou SPD 28. 8. → 27. 8.; příčinou byl
dopočet z relativního tvaru („4 d"), dnes už se čte absolutní datum
přímo z Facebooku. **Dvě nové technické překážky u sociálních sítí,
obě zapsané do `o-webu/automation-socialni-site.md`:** (1) Facebook u
části stránek rozsypal datum příspěvku do desítek jednoznakových
`<span>` promíchaných s návnadovými znaky — prosté čtení textu vrací
nesmysl nebo datum komentáře místo příspěvku; obchází se čtením znaků
v pořadí podle jejich pozice na obrazovce (`getBoundingClientRect`,
hotový skript je v automation dokumentu). (2) **Instagram přestal
prozrazovat datum posledního příspěvku** — atribut `alt` u obrázků
mřížky teď v české lokalizaci obsahuje popisek příspěvku místo dřívějšího
`"Photo by … on September 01, 2026."`, `?hl=en` to nezmění, `time[datetime]`
ani odkazy `/p/<kód>/` se odhlášené relaci nevykreslí a
`/api/v1/users/web_profile_info/` vrací HTML místo JSON; u obou
instagramových účtů proto aktualizován jen počet sledujících a datum
poslední aktivity ponecháno na hodnotě z posledního úspěšného čtení.)

2. září 2026 (na žádost uživatele prohledán celý archiv jednání —
`jednani/archive-2026-08-04.json` (2021–7/2026) a `jednani/pecky-
jednani.json` pro srpen 2026, mimo záběr staršího archivu — a fulltext
Pečeckých novin 2008–2026, hledání zmínek o projektu tělocvičny pro
sekci Tělocvična. Do `content/telocvicna.html` doplněny: (1) nová
podsekce „Historie projektu (2008–2022)“ — zápis Rady z 1. 9. 2008
(starosta Milan Urban) dělí „II. etapu dostavby ZŠ“ na vývařovnu a
tělocvičnu/aulu se zhotovitelem PD Ateliér A11 Hradec Králové; táž
firma znovu 2017; nová smlouva s OV ARCHITEKTI s.r.o. 2018 (studie od
nuly); zhotovitelem PD je 2022 už třetí kancelář, Atelier A99 s.r.o.
Dokumentace tak nesahá k roku 2015, jak se traduje mezi občany (a jak
tvrdí i needitovaná výzva v `telocvicna/vyzva.html`), ale minimálně
k roku 2008 — nikde v archivu do 8/2026 se přitom neobjevuje zmínka o
pilotách. (2) 3 nové řádky časové osy ze zápisů Rady, které dosud
sekce nepokrývala: RM 28/2026 (10. 8.) — nejstarší dohledaná zmínka o
„utržených pilotách“, 16 dní před zápisem ZM; RM 29/2026 (17. 8.) —
svolání mimořádného ZM právě kvůli tomu; RM 30/2026 (24. 8.) —
„opatření vyvolaná pozastavením stavby“, tedy stavba byla zastavená
ještě před zápisem ZM. Přidán i řádek o RM 31/2026 (31. 8., bod
„Dodatek č. 1 k SoD“) s poznámkou, že zápis/usnesení k tomu zatím
nejsou zveřejněné. Detaily a zdroje v `telocvicna/README.md`.)

2. září 2026 (na žádost uživatele odebrán blok „Veřejná výzva“ z
`content/telocvicna.html` — panel sekce Tělocvična je teď čistě věcný,
stejně jako zbytek webu. Osobní výzva místo toho žije v novém
samostatném souboru `telocvicna/vyzva.html`: needitovaný přepis
uživatelova původního podkladu (jen připojena hlavička/patička webu),
záměrně **mimo strukturu webu** — není v `scripts/build.py` MANIFEST,
nikde na ni nevede odkaz, není v `sitemap.xml`, má `<meta
name="robots" content="noindex, nofollow">`. Detaily v
`telocvicna/README.md`.)

2. září 2026 (přidána nová sekce **Tělocvična** (`/telocvicna/`) —
stavba „Dostavba učeben a tělocvičny ZŠ Pečky“ (205 mil. Kč, zahájena
3. 6. 2026) je od 26. 8. 2026 částečně zastavená: při obnažování šesti
původních pilot podpírajících sousední budovu kuchyně a jídelny se u
tří z nich zjistilo zkrácení cca 2 m a zkoušky PIT nepotvrdily délku
pilot dle zhotovovacích protokolů. Podklad dodal uživatel (návrh
veřejné výzvy), obsah před publikací nezávisle ověřen proti oficiálnímu
zápisu ze zasedání ZM 5/2026 (usneseni.cz, čteno přes claude-in-chrome
kvůli bot-ochraně) a proti videozáznamu na YouTube kanálu města — zápis
potvrzuje technické jádro (6 pilot, PIT zkoušky, dočasné zastavení
prací, i to, že Alena Švejnohová jako předsedkyně kontrolního výboru
byla na jednání omluvena), ale neobsahuje uživatelovu výzvu ani
přisouzení viny konkrétním osobám (Urban, Paluska, Švejnohová) — ty
zůstávají v samostatném bloku „Veřejná výzva“ výslovně označené jako
osobní názor autora webu, ne ověřené tvrzení. Sekce zařazena do
navigace za Plán, `scripts/build.py` MANIFEST/README_TO_SLUG doplněny,
web teď generuje 14 stránek.)

1. září 2026 (denní kontrola zdrojů. **Jednání:** na usneseni.cz nic
nového — Rada 31/2026 (31. 8. 2026) má nadále jen Pozvánku, zápis ani
usnesení zveřejněné nejsou; archiv proto beze změny (286 jednání).
Playlist „Zasedání ZM" na YouTube zkontrolován: nejnovější video je ZM
z 26. 8. 2026, které archiv už má, a **k jednání ZM 3/2026 z 25. 5. 2026
video na kanálu stále chybí** — známá mezera trvá. **Pečecké noviny:**
nejnovější číslo v archivu pecky.cz je nadále 7–8/2026, zářijové vydání
ještě nevyšlo. **Zakázky:** diff proti `zakazky/pecky-zakazky-ids.json` —
175 nalezených ID, 0 nových, 0 zmizelých, soubor nedotčen. **Smlouvy:**
žádná nová smlouva (nejnovější podpis nadále 23. 7. 2026) a souhrnná
čísla z Hlídače státu se drží na snížené úrovni zjištěné 30. 8. 2026
(skupina 179 smluv / 102 075 674 Kč, úřad 46 / 32 831 378 Kč) — pokles
proti 16. 8. (182/47) zůstává nevysvětlený, čísla v sekci Smlouvy proto
i tentokrát **záměrně ponechána beze změny**; k rozhodnutí uživatele.
**Volby 2026:** na úřední desce pecky.cz nalezen nový dokument
„Informace o počtu a sídlech volebních okrsků" (podepsal starosta Milan
Paluska 25. 8. 2026, vyvěšeno 25. 8. 2026) — do sekce přidán blok „Kde
se volí" se **6 okrsky** a jejich sídly (Kulturní středisko, ZŠ Tř. Jana
Švermy 342 pro okrsky 2 a 5, ZUŠ Barákova, Městská knihovna, knihovna
Velké Chvalovice) a poznámkou, že přiřazení ulic k okrskům dokument
neobsahuje; z téhož dokumentu doplněno, že se ve stejných dnech volí
i do třetiny Senátu. PDF je sken, adresy přepsány ručně (OCR vrstva má
překlepy). Zdroj zapsán do `sources.json`. **O webu → Sociální sítě:**
kontrola dnes neopakována — proběhla už dřív téhož dne (14 účtů, viz
předchozí záznam), opakovaný běh po pár hodinách by u malých lokálních
účtů nepřinesl nic nového.)

30. srpna 2026 (**architektura webu přepracována z jednosouborového
`index.html` na vícestránkový statický web**, motivace: web přerostl jednosouborovou
strukturu a chyběly trvalé odkazy na jednotlivé sekce i záložky uvnitř
nich. Obsah rozřezán do `content/<sekce>.html` (13 souborů), sdílené
části do `templates/page.html`, `assets/nav.html`, `assets/footer.html`,
`assets/styles.css`, `assets/common.js` (nav, tabulky, subtaby — teď
s trvalým odkazem na konkrétní záložku přes hash, např.
`/pozemky/#prodej`, dřív subtaby neměly URL vazbu vůbec) a
`assets/helpers.js` (funkce sdílené mezi Jednáním/Novinami/Lidmi:
`jEscapeHtml`, `jNorm`, `jHighlight`, `jInitials`). Nový
`scripts/build.py` skládá z těchto částí všech 13 veřejných stránek
(`/`, `/jednani/`, `/noviny/`, `/lide/`, `/plan/`, `/volby/2018/`,
`/volby/2022/`, `/volby/2026/`, `/smlouvy/`, `/zakazky/`, `/pozemky/`,
`/pokladna/`, `/o-webu/`) + `sitemap.xml`/`robots.txt` a validuje
HTML/JS. Staré odkazy typu `pecky.online/#pozemky` přesměrovává redirect
v `content/domu.html` na novou adresu (mapovací tabulka pro 5 sekcí, kde
se nová cesta liší od starého `data-panel` slugu: `zpravodaj`→`/noviny/`,
`owebu`→`/o-webu/`, `volby2018/2022/2026`→`/volby/RRRR/`). Zjištěná
a opravená chyba při migraci: `lApplyRoute()` v Lidé očekávala vždy hash
začínající `lide` (na jednostránkovém webu tam vždy byl), na samostatné
stránce `/lide/` bez hashe proto adresář vůbec nevykreslila — opraveno
uvolněním podmínky. Ověřeno jsdom smoke testem (13 stránek bez JS chyb,
fetch dat v Jednání/Novinách/Lidech, deep link na osobu, subtaby s
hashem) a samostatným testem redirect logiky (19+7 testů, vše OK) i
kontrolou, že všech 524 statických odkazů/src na vygenerovaných
stránkách míří na existující soubory. Staré duplicitní samostatné
stránky `pecky-jednani/index.html` a `pecky-noviny/index.html` smazány
(nahradily je plnohodnotné `/jednani/` a `/noviny/`). `update-pozemky.py`
upraven, aby psal do `content/pozemky.html` místo přímo do `index.html`
— dokumentace (`CLAUDE.md`, `pecky-jednani/automation-katastr-parcely.md`,
`pecky-jednani/README.md`, `pecky-noviny/README.md`,
`pecky-pozemky/README.md`, `pecky-zakazky/README.md` a další sekce)
aktualizována. Nepublikováno na GitHub — čeká na výslovné „Publikuj".)

30. srpna 2026 (denní kontrola čtyř zdrojů. **Jednání:** na usneseni.cz
přibyla Rada 31/2026 (31. 8. 2026) — zatím jen s Pozvánkou, přidána do
`pecky-jednani/pecky-jednani.json` jako záznam s `resolutions: []`,
`links.minutes`/`resolutions`/`pdf` = `null`, `time: "15:00"`, `venue`
a 11 body agendy vytaženými z PDF pozvánky přes pdf.js v prohlížeči
(postup viz `pecky-jednani/README.md` → „Jednání jen s Pozvánkou").
Při té příležitosti **přepočteny hodnoty v `meta`**, které se rozešly se
skutečností: `resolutions_count` 2743 → 2749 a `agenda_items_count`
4062 → 4074 (počítáno ze samotných dat, dřívější čísla nezahrnovala
přírůstek Rady 30/2026). Ověřeno, že usnesení ZM 5/2026 je na webu
nadále jediné (UZ-33-5/26) a že v playlistu „Zasedání ZM" stále chybí
video k ZM 3/2026 (25. 5. 2026) — známá mezera trvá. **Pečecké noviny:**
nejnovější číslo v archivu pecky.cz je 7–8/2026, tedy beze změny.
**Zakázky:** diff proti `pecky-zakazky/pecky-zakazky-ids.json` — 175
nalezených ID, 0 nových, 0 zmizelých, soubor nedotčen. **Smlouvy:**
žádná nová smlouva (nejnovější podpis je nadále 23. 7. 2026, už na webu),
ale konektor Hlídače státu vrací u téhož dotazu **méně** záznamů než při
kontrole 16. 8. 2026 — skupina 179 smluv / 102 075 674 Kč místo 182 /
102 416 276 Kč, samotný úřad 46 / 32 831 378 Kč místo 47 / 33 132 977 Kč.
Souhrnná čísla v sekci Smlouvy proto **záměrně ponechána beze změny** —
úbytek záznamů v registru není vysvětlený a přepsat ho naslepo by bylo
horší než přiznaná datace snímku; k rozhodnutí uživatele.)

25. srpna 2026 (pravidlo naplněno u Voleb 2022: do subpanelu „Výsledky voleb"
přidán blok „Kdo byl zvolen" — tabulka vedení a rady (7) s uskupením a
poměrem hlasů, každý řádek odkazuje na vlastní usnesení, a tabulka zbylých
14 zastupitelů po uskupeních, plus odkazy na zápis, všech 33 usnesení a
videozáznam ustavujícího zasedání. Při přípravě zjištěno, že **složení se
od ustavení dvakrát změnilo**, takže panel Lidé a Výsledky voleb 2022 se
už rozcházejí: Jaroslava Vosecká složila slib za uvolněný mandát Lenky
Třískové (ZM 4/2024, 11. 9. 2024) a Ondřej Schulz nastoupil po
Bc. Ivetě Dvořákové (ZM 1/2025, 26. 2. 2025). Obě změny popsány v
`pecky-volby/2022/README.md`; dřívější tvrzení v `pecky-lide/README.md`,
že se složení nezměnilo, opraveno. Uskupení Dvořákové a Třískové není
v usneseních uvedeno — dopočítáno z počtu mandátů a z kandidátky
náhradníků, na webu přiznáno jako odvozený údaj.)

25. srpna 2026 (nové pravidlo pro volební panely: subpanel „Výsledky voleb"
má u proběhlých ročníků uvádět jmenovitě zvolené vedení, radu i zbytek
zastupitelstva, zdrojem je ustavující zasedání ZM, ne výsledky voleb.
Zapsáno do `pecky-volby/README.md` vč. rozlišení „Lidé = aktuální stav,
Volby = stav při ustavení"; do `pecky-volby/2022/README.md` doplněna
konkrétní kotva — ZM 7/2022 z 20. 10. 2022 (volby 23.–24. 9. 2022) a
tabulka 7 zvolených členů vedení a rady s usneseními `UZ-90-7/22` až
`UZ-96-7/22` a poměry hlasů, ověřeno proti archivu jednání. U ročníku
2018 popsána mezera (usneseni.cz sahá jen do dubna 2021, ustavující
zasedání 2018 tam není), u 2026 poznámka hlídat ustavující zasedání
cca v listopadu 2026. Samotný obsah do `index.html` zatím nedoplněn —
jmenný seznam je nadále jen v panelu Lidé.)

24. srpna 2026 (tabulka „Barevná paleta uskupení" přesunuta z kořenového
`README.md` do `pecky-volby/README.md`, kde je pravidlo nejblíž práci
s volebními panely; v kořeni zůstal odkaz a samotné pravidlo, odkaz
opraven i v `pecky-lide/README.md`. Při přesunu tabulka ověřena proti
`index.html` a **opravena chyba**: NAŠE PEČKY měly uvedeno `#E20514` /
`#F9CDD2`, skutečnost je `#4A4A4A` / `#DADADA` (staré hexy se na webu
nevyskytovaly vůbec). Tabulka doplněna o KSČM (`#C1272D`, 2018), Pečky
srdcem (`#2E7D32`, 2026), sloupec s ročníky, názvy uskupení napříč
ročníky a názvy uskupení napříč ročníky. Zároveň doplněny chybějící CSS
definice v `index.html`: `.person-card.party-kscm` (`#F1CFD1`/`#C1272D`),
`.person-card.party-peckysrdcem` (`#D1E2D2`/`#2E7D32`) a
`party-peckypecakum` přivěšená ke sdruženému selektoru s `party-snk`.
Odstíny pozadí dopočítané stejným poměrem (78 % bílé), jakým vznikly
stávající — vzorec sedí na existující hodnoty na desetinu přesně.
Kontrolou pokrytí ověřeno, že všech 8 tříd použitých v HTML má teď
pravidlo. Kartičky programů (`.promise-card`) barvu uskupení nepřebírají
záměrně, barvu tam nese jen tečka `.swatch`.)

24. srpna 2026 (dokončeno stěhování obrázků k sekcím: 54 souborů z kořenové
`img/` přesunuto do složek volebních ročníků — `img/volebni-programy-2018/`
→ `pecky-volby/2018/volebni-programy-2018/`, `img/volebni-programy-2022/`
→ `pecky-volby/2022/volebni-programy-2022/` a `img/zastupitele/` (42
portrétů) → `pecky-volby/2022/zastupitele/`. Všech 67 odkazů v `index.html`
přepsáno na nové cesty a ověřeno, že se všechny lokální odkazy ve všech
třech stránkách rozklíčují na existující soubory. V kořenové `img/`
zůstávají jen celowebové `favicons/` a `peckybot/`. Umístění obrázků
zdokumentováno v `pecky-volby/README.md`, `pecky-volby/2018|2022/README.md`
a `pecky-lide/README.md`.)

24. srpna 2026 (soubor `pecky-zakazky-ids.json` přesunut z kořenové složky
`data/` do `pecky-zakazky/`, stejná konvence jako `pecky-jednani/`
a `pecky-noviny/`; `data/` tím zaniká. Pracovní postup denního diffu ID
zakázek, popis struktury souboru a známé mezery přesunuty z pole `note`
uvnitř JSONu do `pecky-zakazky/README.md`, které je nově hlavním
referenčním dokumentem sekce. Historické záznamy níže popisující starší
cestu `data/pecky-zakazky-ids.json` jsou ponechány beze změny jako dobový
záznam.)

21. srpna 2026 (na žádost uživatele: do archivu `pecky-jednani.json` doplněna 2 jednání,
která mají na usneseni.cz zatím jen Pozvánku — Zastupitelstvo 5/2026 z 26. 8. a Rada
30/2026 z 24. 8., archiv nyní 285 jednání; agenda obou vytažena přímo z PDF pozvánky
přes pdf.js v prohlížeči, ne jen odkaz. Dále opraven nesoulad v číslování videí na
YouTube kanálu města: jednání 3/2026 (25. 5. 2026) nemá záznam vůbec, video s titulkem
„ZM Pečky č. 3/2026" patří ve skutečnosti jednání 4/2026 — obě jednání teď mají pole
`video_note` s vysvětlením, viditelné i v panelu Jednání na webu. Detaily viz
`pecky-jednani/README.md`.)

21. srpna 2026 (sekce Jednání přesunuta do vlastní složky `pecky-jednani/`,
stejná konvence jako `pecky-noviny/` — `pecky-jednani.json` a
`archive-2026-08-04.json` přesunuty ze `sources/`, které tím zaniklo,
`README.md`/`SPEC.md`/`AUTOMATION.md` přesunuty se souborem archivu; nové
prázdné `Data/` a `img/` vyhrazené pro budoucí lokální archiv; nová
samostatná stránka `pecky-jednani/index.html` se stejným obsahem jako panel
Jednání. Všechny odkazy na staré cesty (`data/pecky-jednani.json`,
`sources/*`) v `index.html` a tomto souboru aktualizovány — historické
záznamy níže popisující starší cesty jsou ponechány beze změny jako
dobový záznam.)

20. srpna 2026 (kontrola zdrojů na výslovnou žádost uživatele: do `data/pecky-jednani.json`
doplněna 2 nová jednání Rady města — 28/2026 z 10. 8. 2026 (5 usnesení UR-259 až UR-263) a
29/2026 z 17. 8. 2026 (6 usnesení UR-264 až UR-269); archiv nyní čítá 283 jednání / 2 742
usnesení, promítnuto i do statických zmínek počtu v sekcích Plán a O webu. Mimoto zjištěno a
opraveno, že smlouvy zachycené při běhu 16. 8. 2026 (dar — zdravotnický batoh; spolupráce
Digitální odysea 26/27) byly zapsané v README/sources.json, ale chyběly v samotném
`index.html` — doplněny se stejnými částkami jako tehdy zaznamenané. Pečecké noviny a Zakázky
zkontrolovány, beze změny. Pozn.: nový plný snímek `sources/archive-2026-08-20.json` podle
`sources/SPEC.md` nebyl vytvořen kvůli velikosti souboru v tomto prostředí — aktuální je jen
odvozený index `data/pecky-jednani.json`; kompletní snímek doplnit při příštím spuštění
plného scraperu.)

16. srpna 2026 (sekce Zpravodaj přesunuta do vlastní složky `pecky-noviny/`
— obálky, fulltext, lokální kopie PDF i samostatná stránka na jednom místě;
přidány náhledy jednotlivých stránek u výsledků fulltextového hledání,
generované `pecky-noviny/render_pages.py`.)

16. srpna 2026 (denní kontrola zdrojů: do sekce Smlouvy doplněny 2 nové smlouvy
zachycené konektorem Hlídače státu — „Dar — zdravotnický batoh" 10 381 Kč
(Krajské ředitelství policie Středočeského kraje, 22. 7. 2026) a „Smlouva o
spolupráci — Digitální odysea 26/27" bez ceny (Sdružení knihoven ČR, Městská
knihovna Svatopluka Čecha, 14. 7. 2026); součty aktualizovány na 182 smluv ve
skupině (102 416 276 Kč) a 47 smluv jen za úřad (33 132 977 Kč). Jednání a
usnesení, Pečecké noviny a Zakázky zkontrolovány, beze změny — viz poznámka
u příslušných zdrojů v sources.json.)

6. srpna 2026 (nový zdroj knihovnapecky.cz → odhalil `pecky.as4u.cz`, čitelnou verzi
oficiálního webu města bez bot-ochrany. Uzavřena mezera u zákona 106/1999 Sb.
Oba zdroje zapsány do sources.json, doplněno pravidlo č. 6 do metodiky ověřování.)

6. srpna 2026 (na stránku Plán přidána sekce „Jak se plán plní?“ — spárování
vybraných položek plánu s archivem usnesení, dotacemi a Pečeckými novinami:
8 projektů se stavem, zjištění o dotačně řízených prioritách a explicitní
poznámka o hranicích srovnání. Zároveň do README doplněna povinná metodika
ověřování.)

6. srpna 2026 (přidána nová stránka Plán — souhrn Strategického plánu rozvoje
města Pečky 2016–2026: perex, klíčová čísla, konkrétní projekty a zjištění,
že sledování plnění aktivit se v dokumentu po roce 2017 přestalo aktualizovat.
Zařazena do navigace hned za stránku Lidé.)

6. srpna 2026 (denní kontrola zdrojů: do sekce Zakázky doplněna 1 nová zakázka
nalezená diffem proti `data/pecky-zakazky-ids.json` — P26V00002056, Obnova
dětského hřiště Sídliště, 18. 6. 2026, cena neuvedena. Jednání/usnesení,
Pečecké noviny a Smlouvy/dotace přes Hlídače státu zkontrolovány, beze změn.)

6. srpna 2026 (do sekce Pokladna přidán blok Bankovní účty — 9 konkrétních čísel
účtů u 5 bank dohledaných v auditorské zprávě k Závěrečnému účtu 2025, plus
souhrnné zůstatky a poznámka, že žádný účet není „transparentní")

6. srpna 2026 (přidána sekce Zakázky — výřez veřejných zakázek Města Pečky
z Hlídače veřejných zakázek, 193 nalezených záznamů)

6. srpna 2026 (přidána sekce Pokladna — rozpočet a hospodaření města z Monitoru
Státní pokladny a přehled dotací z Registru dotací)

5. srpna 2026 (doplněn jmenný seznam zastupitelstva a kompletní archiv
Pečeckých novin z pecky.cz — obě dřívější mezery vyřešeny procházením webu
přes prohlížeč, který bot ochranu neblokuje)
