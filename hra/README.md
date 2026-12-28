# Hra Prolet nad Pečkami

Samostatná statická hra „Prolet nad Pečkami“ (3D prolet nad
pamětihodnostmi Peček) publikovaná 28. 12. 2026 na přímé adrese
`/hra/`.

- Záměrně bez odkazu odkudkoli z webu (navigace, patička, sitemap) a
  s `noindex, nofollow` v hlavičce `index.html` — stránka má existovat
  jen na přímé adrese.
- Není to sekce generovaná `scripts/build.py`: `index.html` je statický
  snímek prostoru Prolet nad Pečkami (slug `prolet-nad-peckami`,
  jeden soubor včetně knihovny Three.js a dat OpenStreetMap) a build
  ho nepřepisuje ani nepřidává do sitemapy.
- Aktualizace = znovu exportovat hru ze prostoru (artifact.export)
  a znovu doplnit meta robots noindex, nofollow za meta viewport.
- Od 29. 12. 2026 do 4. 1. 2027 se kopie synchronizuje denně:
  ranní úloha po přidání nové pamětihodnosti do prostoru zapíše
  stejný export i sem (jen soubor `hra/index.html`, viz oprávnění
  rutiny v `MUSE.md`).
