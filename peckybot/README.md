# PečkyBot

Robot (AI), který sestavuje projekt pecky.online. Maskot PečkyBot (`img/peckybot/`:
`welcome.png`, `thinking.png`, `error.png`) se objevuje v patičce a od 5. 10. 2026
je i chatbotem na stránce `/peckybot/`. V této složce jsou uloženy jeho jednotlivé skilly.

Hlas, hodnoty a zvyklosti maskota popisuje [OSOBNOST.md](OSOBNOST.md), co umí
a co ne [SCHOPNOSTI.md](SCHOPNOSTI.md).

## Chatbot (`/peckybot/`)

Návštěvník píše dotaz, stránka ho pošle Cloudflare Workeru, ten v indexu webu najde
nejlepší úryvky a se zdroji se zeptá Claude API. Odpověď přijde s odkazy na zdroj
(`[1]` → odkaz na jednání, osobu nebo sekci).

```
prohlížeč (content/peckybot.html)
   │  POST /chat {messages}
   ▼
Cloudflare Worker (peckybot/worker/)  ── limity a rozpočet ──▶ KV (BUDGET)
   │  1. hledá v peckybot/index.json + peckybot/chunks/*.json (stahuje z webu);
   │     archiv starších jednání (peckybot/archiv/) načítá líně jen na požádání
   │  2. volá Claude API (ANTHROPIC_API_KEY je jen secret ve Workeru)
   ▼
odpověď {answer, sources}
```

| Soubor | Co to je |
|---|---|
| `content/peckybot.html` | stránka s chatem (tělo panelu), `needit` vygenerovaný `peckybot/index.html` |
| `config.json` | `{"api": "<URL Workeru>/chat"}`; prázdné = chatbot vypnutý (stránka ukáže „zatím není spuštěný“) |
| `index.json`, `chunks/*.json` | znalostní index, **generuje build** (`scripts/build_peckybot_index.py`), ručně needitovat |
| `archiv/index.json`, `archiv/chunks/*.json` | archivní rejstřík: starší jednání z úřední desky (2013 – duben 2021), stejný formát, lokální id; **generuje build** |
| `worker/` | kód Cloudflare Workeru + testy, postup nasazení v `worker/README.md` |

### Hlavní index a archiv
Build (`scripts/build_peckybot_index.py`) zapisuje dva rejstříky se stejným formátem a vlastním otiskem `h`: hlavní (`index.json`, ≈ 1,6 MB, ≈ 4 700 úryvků) a archivní (`archiv/index.json`, ≈ 1,3 MB, ≈ 3 500 úryvků). Co patří do archivu, určuje jediná funkce `is_archiv()` (titulky „Rada (“ / „Zastupitelstvo (“ = zápisy z úřední desky před usneseni.cz, a RM/ZM z usneseni.cz do roku `ARCHIV_DO_ROKU` = 2022). Shrnutí jednání před 2025 (`SHRNUTI_OD`) ve fulltextu nejsou; kalendářní události starší než 7 dní (`KALENDAR_ZPET_DNI`) bot nezná, takže build musí běžet aspoň denně. Id úryvků jsou lokální v každém rejstříku; zásah nese `src: "main"|"archiv"`.
Worker hledá vždy v hlavním rejstříku; archiv stahuje a prohledává (`searchAll()` v `worker/src/search.ts`, sdílí ho eval) jen když (a) dotaz zmiňuje rok 2013–2021 nebo slova dříve/historie/archiv/tehdy/v minulosti/před lety/starší, nebo (b) hlavní výsledky jsou slabé (`isWeak`) či s nejlepším skóre pod 4. Archivní skóre se násobí 0,85, aby při shodě vyhrál novější úryvek. Nástroj `hledej_text` s typem „archiv“ hledá jen v archivu.

### Co je v indexu
Zdroje, které generuje `scripts/build_peckybot_index.py` (jednání, lidé, sekce) a `scripts/peckybot_sources.py` (ostatní):
- **jednání** zastupitelstva a rady (`jednani/pecky-jednani.json`): bod programu, důvodová zpráva, usnesení s hlasováním, přehled každého jednání s programem; odkaz `/jednani/RRRR-MM-DD-typ/` (z id `typ-RRRR-MM-DD`)
- **starší jednání z úřední desky** (`jednani/starsi-jednani.json`, od 8. 10. 2026): zápisy rady 2015–2016 a usnesení zastupitelstva 2015–2021 (72 ze 74, u dvou chybí soubor) po úryvcích (≈ 2 100), tituly „Rada (d. m. rrrr) — zápis/usnesení z úřední desky (i/n)“; **jsou v archivním rejstříku** (`archiv/`), ne v hlavním
- **lidé** (`lide/people.json`): všech 444 osob; jméno s tituly, funkce, uskupení, dřívější příjmení, bio, e-mail, telefon (ústředna se nezapisuje)
- **statické texty sekcí** Plán, Tělocvična, Pozemky, Prostory, Pokladna, Smlouvy, Zakázky, Volby 2018/2022/2026, O webu a podstránky Kdo vede Pečecké noviny, Zhlédnutí záznamů zastupitelstva, Odpracované hodiny; dělené podle nadpisů
- **komise, výbory, školská rada** (`jednani/komise.json`, `vybory.json`, `skolska-rada.json`): hlavička jednání, docházka, shrnutí a usnesení s hlasováním
- **příští jednání** (`kalendar/udalosti.json`, jen rada, zastupitelstvo a výbory): termíny dosud nekonaných jednání; tituly „Příští jednání“ / „Příští zasedání …“. Ostatní kalendář (akce, kurzy, svoz odpadu, sběrný dvůr) PečkyBot záměrně nezná, aby se soustředil na jednání.
- **organizace** (`lide/organizations.json`): adresa, IČO, web, hodiny, propojení lidé; tituly „Organizace — …“
- **Pečecké noviny** (`noviny/`): jeden úryvek na číslo s odkazem na PDF
- **Pravidla pro vydávání Pečeckých novin** (`noviny/Data/pravidla_pro_vydavani_PN (2026).pdf`, od 16. 10. 2026): úryvky po článcích I–X (redakční rada, editorka, honorování příspěvků, inzerce, financování); text z PDF je vedle v `.txt` (`pdftotext`), generuje `chunks_noviny_pravidla()` v `scripts/peckybot_sources.py`; po výměně PDF `.txt` přegenerovat; typ nástroje `hledej_text` „noviny“
- **Na oběd**: restaurace a další podniky s adresou, telefonem a hodinami (bez menu)
- **shrnutí jednání** (`jednani/shrnuti/*.md`, od 15. 10. 2026): nejdůležitější témata a shrnutí jednání; v `cti_dokument` jako pole `shrnuti_jednani`
- **absence zastupitelů** (`jednani/absence.json`)
- **voda** (`voda/ceny.json`, `upravna.json`, `vodojem.json`, `rozbory.json`, od 18. 10. 2026): aktuální cena vodného a stočného, historie ceníku po letech (a chybějící roky), úpravna vody a vodojem (fakta, mezery, časová osa), přehled rozborů pitné vody; generuje `chunks_voda()` v `scripts/peckybot_sources.py`; odkazy `/voda/`

Mimo index zůstává úřední deska, plné texty novin a denní menu. Na dotazy k novinám PečkyBot podle `worker/src/prompt.ts` vždy uvede, že má jen úvodní stránky čísel, ne celé texty (Pravidla pro vydávání jsou výjimka). Odpověď vzniká ze 8 úryvků, takže PečkyBot **nespočítá a nesečte** (na „kolik…“ nedá spolehlivý počet).
Index se přegeneruje při každém `python3 scripts/build.py`; kolik úryvků se zapsalo,
vypíše build. Soubory se přepisují jen při změně obsahu a nová jednání přibývají na
konec, takže v gitu se mění hlavně rejstřík a poslední dávky.

### Rozpočet (10 USD měsíčně)
- Worker na Cloudflare Free (100 000 požadavků denně) stojí 0 Kč. Rejstřík je malý (≈ 1 MB) a texty se stahují po dávkách právě kvůli limitu CPU na volání.
- Claude API: výchozí model `claude-sonnet-5-5` (2 / 10 USD za milion vstupních / výstupních tokenů). Typický dotaz (≈ 5 000 vstupních a ≈ 400 výstupních tokenů) vychází na ≈ 0,014 USD, měsíční strop 8 USD tak vystačí na zhruba 550 dotazů.
- Worker si počítá odhad útraty z `usage` v KV a po dosažení `MONTHLY_BUDGET_USD` (8) přestane odpovídat. Zbylé 2 USD jsou rezerva na odchylku odhadu. Navíc nastavit **měsíční limit útraty v Anthropic Console** (tvrdý strop).
- Další pojistky: `DAILY_PER_IP` (15 dotazů na IP za den), `DAILY_GLOBAL` (250 dotazů za den), délka dotazu 600 znaků, `max_tokens` 1500, jen povolený `Origin`.

### Nástroje
Odpověď má dvě fáze (`worker/src/answer.ts`): nejdřív se jako dosud vyhledá 8 úryvků a jdou s dotazem do **prvního** volání modelu; model k tomu dostane i nástroje. Většina dotazů skončí hned (jedno volání, ≈ 0,014 USD). Jen když úryvky nestačí (výčty, počty, termíny, kontakty), model zavolá nástroj; **nejvýš 3 kola**, potom se zavolá ještě jednou bez nástrojů (`tool_choice: none`).

| Nástroj | Data | K čemu |
|---|---|---|
| `hledej_text(dotaz, typ?)` | rejstřík | druhé hledání jiným dotazem, volitelně jen Lidé/Organizace/Web/jednání/komise/noviny |
| `osoba(jmeno)` | `data/osoby.json` | fuzzy (bez diakritiky, skloňování) podle jména/funkce; kontakty |
| `slozeni(organ)` | `data/slozeni.json` | rada, zastupitelstvo, výbory, komise, školská rada, starostové |
| `jednani(typ?, od?, do?, hledej?, nejnovejsi?)` | `data/jednani.json` | seznam jednání, max 15, od nejnovějšího, s `id` a `dostupne`; `nejnovejsi: true` = poslední jednání (s typem dvě, bez typu od každého druhu) → pak `cti_dokument` |
| `cti_dokument(id, bod?)` | `data/jednani/<id>.json` | obsah jednoho jednání: body, zprávy, usnesení, hlasování; s `bod` jeden bod podrobně; jen pozvánka → `poznamka` a `dostupne:["pozvanka"]` |
| `uredni_deska(hledej?, od?, do?)` | `data/uredni-deska/<rok>.json` | názvy, data a odkazy dokumentů úřední desky od 2015, max 20, rozsah nejvýš 3 roky, výchozí poslední rok |
| `pocet_bodu(klicova_slova, od?, do?, typ?)` | `data/jednani.json` | počet BODŮ PROGRAMU s danými slovy, po letech + příklady |

- Data generuje `scripts/build_peckybot_tools.py` (viz `data/SCHEMA.md`); Worker je stahuje s `?h=<otisk rejstříku>` a drží v paměti 5 minut, vždy jen soubor, který nástroj potřebuje (CPU limit 10 ms na požadavek).
- Výsledky jsou JSON do ≈ 1 500 tokenů (tvrdý řez 6 000 znaků); `cti_dokument` do ≈ 5 000 tokenů (13 000 znaků): celé jednání se postupně zkracuje (zprávy 900 → 350 → 150 → 0 znaků, usnesení 500 → 120), pak ubývají body od konce; detail bodu přes `bod`. Čtení jednání přidá ≈ 0,01 USD za každé další kolo (vstup 2 USD / M tokenů), tedy ≲ 0,02 USD; strop 0,06 USD na dotaz a 3 kola platí dál. Soubor jednání se stahuje s `?h=` a drží v paměti Workeru 5 minut (nejvýš 24 souborů); CPU jako u ostatních dat (jeden malý soubor na volání). Každá položka nese číslo zdroje `n`, které navazuje na úvodní úryvky; stránce se vrací jen zdroje, na které odpověď odkazuje.
- Pojistky: cena jednoho dotazu se sčítá přes všechna volání a po překročení 0,06 USD se další kola nespouštějí; útrata se zapisuje (`recordSpend`) po každém volání. Chybný nebo neznámý nástroj se vrátí modelu jako `is_error`. `meta` (tokeny, cena, `tools[]`, `retrieved[]`) sčítá všechna volání.
- Systémový prompt a definice nástrojů mají `cache_control`; do ceny se zápis do cache počítá 1,25×, čtení 0,1×.
- Odhad ceny: bez nástrojů ≈ 0,014 USD; s jedním nástrojem ≈ 0,02–0,03 USD (druhé volání má úvodní úryvky + výsledek); se 3 koly nejvýš ≈ 0,06 USD.
- Kontroly: `npm test` (vykonavatelé nad fixturami v `worker/test/fixtures/`, smyčka s falešným klientem), `node eval/tools.mts` (vykonavatelé nad skutečnými `data/*.json`, bez LLM), `PECKYBOT_URL=… EVAL_TOKEN=… node eval/e2e.mts` (25 živých dotazů, stojí peníze, vyžaduje, aby Worker při platném `X-Eval-Token` vracel `nastroje` a `naklad_micro`).

### Model a změna rozpočtu
Model se mění v `worker/wrangler.toml` (`MODEL`). Levnější `claude-haiku-4-5` (1 / 5 USD) zhruba zdvojnásobí počet dotazů, dražší `claude-opus-5-5` (4 / 20 USD) ho zhruba zmenší na polovinu. Ceny jsou v `PRICES` v `worker/src/index.ts`; neznámý model se počítá nejdražší sazbou.

### Texty a pravidla odpovědí
Pravidla pro model jsou v `worker/src/prompt.ts` (odpovídat jen ze zdrojů, uvádět `[n]`, česky, bez „my“, nehodnotit politiky, bez právních rad). Při změně pravidel nebo copywritingu upravit tam.

### Zapnutí a vypnutí
1. Nasadit Worker podle `worker/README.md`.
2. Vepsat jeho URL do `config.json` (`"api": "https://…/chat"`), build, commit, push.
3. Teprve potom přidat odkaz na `/peckybot/` do `assets/nav.html` nebo `assets/footer.html`.
4. Vypnout: `"api": ""`.

### Ověření
- `cd peckybot/worker && npm test` — vyhledávání, shoda tokenizace s Pythonem, limity, rozpočet (volání Claude API je v testu napodobené).
- `npm run typecheck`.
- `npm run eval` — offline měření kvality hledání: 101 dotazů v `worker/eval/queries.json` s očekávaným zdrojem mezi prvními výsledky (výsledek podle kategorií a MRR; stav 27. 12. 2026: 93/101, MRR@8 0,745). Pevné „dnes“ je `TODAY` v `eval/run.mts`; očekávání vázaná na „poslední radu“ se posouvají spolu s ním. Po každé změně indexu nebo `src/search.ts` pustit a hlídat, že čísla neklesla; nový typ dotazu, který selhal, přidat do `queries.json`. Známé mezery: starší jednání z archivu, když hlavní rejstřík najde podobný novější bod (#23, #24, #29, #30); datum voleb a počet uskupení na stránce Volby 2026; součet dotací (Pokladna); Strategický plán proti stejnojmenným bodům jednání.

### Hledání
`worker/src/search.ts`: slova bez diakritiky zkrácená na 6 znaků, váha TF-IDF, titulek má dvojnásobnou váhu. Navíc synonyma (`src/synonyms.ts`, 18 skupin, váha 0,5), předpony pro tvary slov, zvýhodnění podle záměru dotazu (kontakt, „kdo je“, kalendář, číslo jednání, datum) a nejvýš 4 výsledky ze stejného jednání. `tokenize()` musí zůstat shodná s Pythonem (hlídá test).

### Záznamy a hodnocení
Měření skutečného provozu (databáze Cloudflare D1 `peckybot-log`, vazba `LOG`, schéma `worker/schema.sql`). Nic se neukládá do KV.
- **Co se ukládá** (tabulka `dotazy`): čas a den, dotaz (nejvýš 300 znaků; e-maily, telefony a dlouhá čísla nahrazena značkami), počet předchozích zpráv, titulky citovaných zdrojů a nalezených úryvků, použité nástroje, model, tokeny a odhad nákladu, zda odpověď přišla z cache, zda odpověď říká „nevím“, doba odpovědi, kód chyby. **Neukládá se IP adresa, cookie ani identifikátor návštěvníka.** Záznamy starší než 90 dní se mažou samy (při zhruba každém padesátém požadavku).
- **Hodnocení**: pod odpovědí jsou tlačítka 👍/👎. `POST /feedback {id, hlas: 1|-1}`; platí jen pro existující odpověď mladší 24 hodin, poslední hlas přepíše předchozí (tabulka `hodnoceni`). Odpověď z `/chat` nese pole `id`.
- **Cache odpovědí** (tabulka `odpovedi_cache`): jen první dotaz konverzace; klíč je sha-256 z data a normalizovaného dotazu (malá písmena, bez diakritiky a interpunkce); platnost 6 hodin; odpovědi typu „nevím“ se neukládají. Zásah z cache nestojí nic, nepočítá se do měsíční útraty ani do `DAILY_GLOBAL`, ale počítá se do `DAILY_PER_IP`. Pořadí: kontrola vstupu → limit na IP → cache → globální limit a rozpočet → odpověď.
- **Měřicí dotazy**: hlavička `X-Eval-Token` shodná se secretem `EVAL_TOKEN` obejde limit na IP a cache; měsíční rozpočet a `DAILY_GLOBAL` platí dál. Řádek je označený `eval = 1` a statistiky ho přeskakují. Skript musí posílat `Origin` z `ALLOWED_ORIGINS`.
- **Vyhodnocení**: `cd worker && npm run stats [-- --days 7]` vypíše dotazy po dnech, podíl „nevím“ a cache, náklady, nástroje, nejčastější dotazy, poslední „nevím“ a odpovědi s 👎. `npm run export-failures` zapíše do `worker/eval/candidates.json` dotazy (`{q, reason: "nevim"|"hlas-"}`), které ještě nejsou v `eval/queries.json`. Oba příkazy volají `wrangler d1 execute --remote`.
- Na stránce `/peckybot/` je u pole pro dotaz upozornění, že se dotazy anonymně ukládají 90 dní.

## MCP server (`/mcp`)

Tentýž Worker nabízí data PečkyBota i jako MCP server na adrese `https://peckybot.dopecek.workers.dev/mcp`, takže se na ně lze ptát přímo z Claude nebo jiného klienta s podporou MCP. Kód je v `worker/src/mcp.ts`.

- **Nástroje** jsou tytéž jako v chatu (`hledej_text`, `osoba`, `slozeni`, `jednani`, `cti_dokument`, `uredni_deska`, `pocet_bodu`), jen pro čtení. Ke každému výsledku je přiložen seznam `zdroje` s úplnými odkazy.
- **Bez Claude API:** odpověď skládá model na straně klienta, takže se nečerpá měsíční rozpočet. Do D1 ani KV se nic neukládá.
- **Bez přihlášení**, data jsou veřejná na webu. Limit je 60 volání nástrojů za minutu na IP (`MCP_LIMIT` ve `wrangler.toml`); je přibližný a počítá se zvlášť v každé lokalitě Cloudflare. Denní strop není; platí denní limit požadavků bezplatného tarifu, společný s chatem.
- **Protokol:** Streamable HTTP bez relací, verze 2026-07-28 i starší s `initialize`.
- Prohlížeč smí volat jen z domén v `ALLOWED_ORIGINS`; klienti bez hlavičky `Origin` projdou.

Připojení v Claude Code:

```bash
claude mcp add --transport http peckybot https://peckybot.dopecek.workers.dev/mcp
```

V aplikaci Claude: Nastavení → Konektory → přidat vlastní konektor s toutéž adresou.
