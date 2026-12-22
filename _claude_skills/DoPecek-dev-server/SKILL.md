---
name: DoPecek-dev-server
description: Spustit lokální dev server pro pecky.online a otevřít ho v Browser pane. Použij, když je potřeba spustit/pustit/otestovat web lokálně, nebo když preview_start s name "DoPecek-main" spadne na "[Errno 1] Operation not permitted" při otevírání scripts/serve.py.
---

# Lokální dev server pecky.online

`preview_start` s `name` (dřív spouštěl server podle `.claude/launch.json`) na
tomhle stroji spolehlivě padal na `[Errno 1] Operation not permitted` při
otevírání `scripts/serve.py` — jde o macOS sandbox/TCC omezení launcher
procesu, který `preview_start` interně používá, ne o chybu v `serve.py`
nebo v repu (viz `TROUBLESHOOTING.md` v kořeni repa, odrážka
o `preview_start`). Neřešit
úpravou skriptu/configu ani opakováním `preview_start` s `name` — rovnou
použít tenhle obchvat.

## Postup

1. **Spustit server na pozadí přes Bash** (ne přes `preview_start`):
   ```bash
   python3 scripts/serve.py > /tmp/pecky-serve.log 2>&1 &
   disown
   ```
   `serve.py` je idempotentní (od 14. 9. 2026) — je-li port 8000 už
   obsazený (typicky server z předchozí relace), jen to vypíše a skončí
   čistě (`exit 0`) místo pádu. Takže tenhle krok je vždy bezpečné
   spustit znovu bez předchozí kontroly, jestli server už neběží.

2. **Ověřit, že poslouchá** (volitelné, ale doporučené hned po startu):
   ```bash
   curl -sS -o /dev/null -w "%{http_code}\n" http://localhost:8000/
   ```
   Očekávaný výstup `200`.

3. **Napojit Browser pane na běžící server:**
   ```
   preview_start({ name: "DoPecek-main" })
   ```
   `.claude/launch.json` je od 15. 10. 2026 jen „attach“ konfigurace (`url`
   + `port`, bez spouštěcího příkazu) — jen se napojí na server z kroku 1,
   nic sám nespouští, takže už nepadá. Nefunguje-li, `preview_start({ url:
   "http://localhost:8000/" })` dělá totéž.
   Web běží na vlastní doméně dopecek.cz na kořeni (`SITE_BASE_PATH = ''`
   ve `scripts/build.py`, od 23. 9. 2026) — žádná subcesta se lokálně
   nesimuluje, kořenově-absolutní odkazy (`/assets/...`) fungují na
   `http://localhost:8000/` beze změny.

4. Server nechat běžet na pozadí po zbytek session — není potřeba ho
   po každém `preview_stop` znovu zabíjet ani spouštět; díky
   idempotenci z kroku 1 stačí při příští potřebě zopakovat krok 1+3.
