# Radil

Samostatná statická aplikace Radil (databáze filmových hlášek, 5 931 hlášek
ze 789 titulů) publikovaná 17. 12. 2026 na přímé adrese `/radil/`.

- Záměrně bez odkazu odkudkoli z webu (navigace, patička, sitemap) a
  s `noindex, nofollow` v hlavičce `index.html` — stránka má existovat
  jen na přímé adrese.
- Není to sekce generovaná `scripts/build.py`: `index.html`, plakáty
  v `assets/posters/` a `assets/scene-embeddings.bin` jsou statický
  snímek prostoru Radil (slug `filmy`) a build je nepřepisuje ani
  nepřidává do sitemapy.
- Sekce Scény hledá hybridně sémanticky: model multilingual-e5-small
  běží v prohlížeči (Transformers.js z CDN) a porovnává popis scény
  s předpočítanými vektory hlášek v `assets/scene-embeddings.bin`
  (int8, 384 dimenzí, ve stejném pořadí jako hlášky v `index.html`).
  Při každé změně databáze hlášek (počet, pořadí i texty) je nutné
  embeddings přepočítat, jinak aplikace spadne na záložní hledání
  podle slov.
- Aktualizace = znovu zkopírovat `index.html`, `assets/posters/`
  a `assets/scene-embeddings.bin` z prostoru a znovu doplnit meta
  robots noindex, nofollow.
