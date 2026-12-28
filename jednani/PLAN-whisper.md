# Plán: přepisy z titulků YouTube znovu přes Whisper

Stav k 28. 12. 2026. Zatím nic z tohoto plánu nespuštěno.

## Rozsah

- **26 zastupitelstev** s přepisem z titulků, 26. 4. 2023 až 16. 12. 2026, asi **70 hodin** záznamu.
- Všechna mají MP3 na webu města i známý posun `audio_offset`.
- Odhad přepisu: asi 14 minut na hodinu záznamu, celkem **16 až 17 hodin** běhu počítače.
- Zvuk: řádově 2 až 3 GB, do repa se neukládá.

## Krok 0: porovnání na jednom jednání (nejdřív)

Jednání 7. 10. 2026 (asi 1 hodina). Porovnat s titulky: jména a místní názvy, čísla,
vynechané pasáže (Whisper u 21. 9. 2022 zřejmě kus řeči vynechal), vymyšlené věty
v tichu. Teprve podle výsledku rozhodnout, zda pokračovat.

Volitelně na stejné ukázce vyzkoušet rychlejší model `large-v3-turbo`.

### Výsledek porovnání (28. 12. 2026)

Kvalita je podobná, Whisper není zřetelně lepší. Shoda slov 88 %, titulky 6 948 slov,
Whisper 6 473 (titulky mají navíc hlavně „eh“, „no“, „teda“). Počet čísel i interpunkce
téměř stejný. Whisper vynechal jednu pasáž mluveného slova (kolem 4:00, asi 30 s);
titulky ji mají. Každý z přepisů má jiné chyby v jednotlivých slovech.
**Doporučení: 26 přepisů z titulků znovu nepřepisovat.** Zbytek plánu platí jen pro
případ, že by se porovnání na starším jednání (2023) ukázalo jinak.

## Krok 1: zdroj zvuku

1. YouTube přes `yt-dlp` (znovu zkusit 28. 12.; 27. 12. po několika stažených
   záznamech chtěl ověření, že nejde o robota). Stahovat po 3 až 4 denně.
2. Když odmítne: MP3 z webu města přes Chrome do
   `jednani/Data/audio-sync/<datum>-mp3.mp3`; skript časy přepočítá na video.

## Krok 2: úpravy před spuštěním

- `whisper-prepisy.py`: přepínač `--prepsat` (dnes hotový přepis nepřepíše);
  starý přepis zůstane v historii gitu.
- Prostředí s `mlx-whisper` přesunout z dočasné složky do trvalé (`~/.venvs/whisper`).

## Krok 3: zpracování po dávkách (4 až 5 jednání za noc, od nejnovějších)

1. Přepis, jeden po druhém.
2. Opravy jmen: ruční položky v `prepisy-opravy.json` byly psané na text titulků,
   projít hlášení „nepoužité položky“.
3. Začátky bodů v `prepisy-body.json`: znovu ověřit všechny.
4. Shrnutí: **nepřepisovat**. Jen ověřit citace a částky proti novému přepisu
   a doplnit, co v titulcích chybělo.
5. Nejistoty do `k-overeni.md`, build, kontrola, commit po dávce.

Dávek vychází 6.

## Rozhodnout

- Nahradit přepisy z titulků, nebo je ponechat tam, kde nevyjdou hůř?
- Upravovat už hotová shrnutí, nebo jen citace a chyby?
