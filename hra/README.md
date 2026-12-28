# Hra Prolet nad Pečkami

Samostatná statická hra „Prolet nad Pečkami“ (3D prolet nad
pamětihodnostmi Peček) publikovaná 28. 12. 2026 na přímé adrese
`/hra/`.

- Odkazuje na ni jen banner na Domů (`_dash_hra()` v `scripts/build.py`,
  obrázek `hra/banner-pilot.webp`). V navigaci, patičce ani sitemap není a
  má `noindex, nofollow` v hlavičce `index.html`.
- Není to sekce generovaná `scripts/build.py`: `index.html` je statický
  snímek prostoru Prolet nad Pečkami (slug `prolet-nad-peckami`,
  jeden soubor včetně knihovny Three.js a dat OpenStreetMap) a build
  ho nepřepisuje ani nepřidává do sitemapy.
- Aktualizace = znovu exportovat hru ze prostoru (artifact.export)
  a znovu doplnit meta robots noindex, nofollow za meta viewport a hned za
  něj značky pro sdílení (`description`, `og:*`, `twitter:*`; vzor je
  v dosavadním `index.html`). Náhled pro sdílení je `hra/og-image.png`
  (1200×630), export ho nepřepisuje.
- Od 29. 12. 2026 do 4. 1. 2027 se kopie synchronizuje denně:
  ranní úloha po přidání nové pamětihodnosti do prostoru zapíše
  stejný export i sem (jen soubor `hra/index.html`, viz oprávnění
  rutiny v `MUSE.md`).
