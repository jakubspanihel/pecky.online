# Obchvat — severní obchvat Peček (silnice II/329)

Stránka `/obchvat/` (hlavní menu v `assets/nav.html`, před Tělocvičnou).
Obsah žije v `content/obchvat.html`; od 25. 10. 2026 se přesunul z dolního
bloku stránky Plán (`content/plan.html`), kde zůstal jen odkaz a řádek
„Severní obchvat“ v tabulkách.

## Obsah
- perex, situační mapa (`obchvat/situace.webp`; výřez z výkresu veřejně prospěšných staveb a opatření územního plánu (úplné znění po změně č. 2, 09/2023): pecky.cz/files/pecky/gallery/18707/699ece575ad43_537641-3.VPS.pdf; legenda barev: červeně plochy a koridory s možností vyvlastnění, modře s možností uplatnění předkupního práva),
- banner „Kde projekt stojí“ pod mapou (krátké shrnutí a seznam úkolů `ul.obchvat-todo` se stavy hotovo / probíhá / nedohledáno; úkol „Výkup pozemků“ měnit spolu s blokem výkupu, poslední doložený krok, datum poslední kontroly zdrojů),
- blok „Výkup pozemků“ v kartě (koláčový graf; při změně počtů přepočítat výseče SVG i legendu; vlastnictví parcel pod trasou podle katastru k 24. 11. 2026; doložené kroky výkupu jsou v hlavní časové ose se štítkem `span.obchvat-stitek`; před aktualizací znovu ověřit: parcely z výroku územního rozhodnutí v `o-webu/uredni-deska-monitoring/Text/2025/as4u-271227/`, RUIAN ID z ČÚZK, vlastníci z Nahlížení do KN po CAPTCHA; jen počty podle typu vlastníka, bez jmen; parcela 531 z rozhodnutí je od 8/2024 rozdělená na 531/1 (směna, UZ-25-2/24) a 531/2, v grafu se počítá 531/2 jako městská),
- časová osa (strom let vlevo, události vpravo, hlavní milníky zvýrazněné; od nejnovějších po nejstarší) od původního územního plánu (před 1998) po právní moc územního
  rozhodnutí (RM 2. 3. 2026), volební programy (karta, textové bloky od nejnovějších voleb), územní plán
  a zástavba lokalit (na konci stránky) a zdroje.

## Zdroje časové osy
Zápisy rady a zastupitelstva z let 2001–2021 jsou v `jednani/noviny-jednani.json`, `starsi-jednani.json`, `as4u-archiv.json`, novější v `pecky-jednani.json`; fulltext novin v `noviny/pecky-noviny.json` (hledat „obchva“, „II/329“). Odkazy na noviny: `/noviny/Data/PN%20RRRR/RRRR-MM.pdf#page=N`.

## Pracovní postup
Nové body (usnesení rady a zastupitelstva k obchvatu, úřední deska — územní,
stavební řízení, výkupy pozemků) doplňovat nahoru časové osy (`li.obchvat-udalost` v bloku roku `section.obchvat-rok`, řazeno od nejnovějších; nový rok i do stromu `nav.obchvat-strom`; hlavní milník má třídu `obchvat-udalost--hlavni`, nadpis `h5` a odkaz ve stromu) a přepsat
banner „Kde projekt stojí“ (text, seznam úkolů, „Poslední doložený krok“; datum „Zdroje zkontrolovány“ přepsat při každé kontrole). Zmínky jednání jsou odkazy `/jednani/#<id>` (viz CLAUDE.md); čísla usnesení na této stránce vedou na detail `/usneseni/#UZ-31-4/23`.
Kontrola při týdenní kontrole Jednání a Úřední desky; stavební povolení
a zahájení stavby zatím v dostupných zdrojích nejsou.
