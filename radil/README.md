# Radil

Samostatná statická aplikace Radil (databáze filmových hlášek, 5 931 hlášek
ze 789 titulů) publikovaná 17. 12. 2026 na přímé adrese `/radil/`.

- Záměrně bez odkazu odkudkoli z webu (navigace, patička, sitemap) a
  s `noindex, nofollow` v hlavičce `index.html` — stránka má existovat
  jen na přímé adrese.
- Není to sekce generovaná `scripts/build.py`: `index.html` a plakáty
  v `assets/posters/` jsou statický snímek prostoru Radil (slug `filmy`)
  a build je nepřepisuje ani nepřidává do sitemapy.
- Aktualizace = znovu zkopírovat `index.html` a `assets/posters/`
  z prostoru a znovu doplnit meta robots noindex, nofollow.
