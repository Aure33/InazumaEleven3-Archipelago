# Carte mémoire d'Inazuma Eleven 3

Une ligne par élément, avec sa source. Statut : 🔍 hypothèse (lue dans le code ou reprise d'IE1 / IE2), 🟡 vu une fois
en jeu, ✅ au moins 2 essais concordants en jeu, dont un après rechargement de la partie. Procédure : skill `ram-diff`.

- **Jeu de référence : la 3DS européenne *Team Ogre Attacks!* (`AXGP`, D10)**.
- **Convention (#18, D15)** : domaine **`FCRAM`** du cœur Encore ; une adresse = **offset dans la FCRAM** (ce que
  prennent `remote.py read/write/dump/watch`, ce qu'affiche `ram_diff.py`, ce que lira le client). Pointeur du jeu
  vers le tas linéaire (0x14xxxxxx) → offset FCRAM = pointeur − 0x14000000 (hypothèse, C12).
- Zones utilisées (C12) : 0–0x2E Mio (tas) et 0x6B–0x7F Mio (code `.text` 0x7AA1000, `.rodata` 0x7A57000, module
  `ina_main3ogre.cro` vers 0x6FCE000). Adresses identiques après un redémarrage complet et en français.
- **Pas de traçage** sur ce cœur (C11) : ordre `watch` + lecture du code ARM11.
- Les adresses DS (domaine « Main RAM », `0x02…`) des ROM japonaises ne servent qu'à comprendre ; elles ne valent pas
  pour la 3DS.

À retrouver en priorité (voir [lecons_ie1_ie2.md](lecons_ie1_ie2.md) §2, §6, §7) : inventaire, coffres ouverts, octets
libres sauvegardés (compteur des objets reçus), étape de l'histoire, compteur d'étapes, position du joueur, carte en
cours, copie de l'en-tête, scène en cours, **état du match (en match / fini : à valider par traçage et score serré,
IE1 C81)**, score et chrono, compteurs de Défis, points (motivation / amitié ou équivalents), recrues.

| Élément | Domaine | Adresse (Team Ogre Attacks! EU) | Taille | Statut | Comment trouvé | Date |
|---|---|---|---|---|---|---|
| **Étape de l'histoire** (variable de script 65541 : chapitre × 10 000 + étape) | FCRAM | **0x72D5018** | 4 (u32) | ✅ | 0 à l'écran titre, 10010 au début de la partie, 10040 au contrôle de Mark (`watch` sur une nouvelle partie, 2 lancements) ; la ROM concorde : `eve31010000` règle 10010, `eve32010010` 10040 (C25) | 2026-12-12 |
| Carte en cours (texte `mrXXyYY`, vide à l'écran titre) — candidat 1 | FCRAM | 0x72DF008 | 8 | 🟡 | photos titre / prologue, 3 lancements EN, EN, FR (C13) ; reste à voir un changement de carte (#10) | 2026-12-12 |
| Carte en cours — candidat 2 | FCRAM | 0x72DF3B8 | 8 | 🟡 | idem (C13) | 2026-12-12 |

## États nommés de Claude

Dossier `ie3_research\states\` (ordres `save <nom>` / `load <nom>`). Un état par étape de l'histoire, nommé
`<version>_chXX_NN_<étape>` (ex. `ogre_ch01_01_debut`).

| Nom | Version | Étape | Où | Remarque |
|---|---|---|---|---|
| `ogre_00_titre` | Team Ogre Attacks! EN | écran titre (« New Game ») | — | réglages D16 |
| `ogre_ch01_01_futur` | Team Ogre Attacks! EN | ch. 1, étape 10040, contrôle de Mark (nom « AP ») | `mr88b41` Future - Street | |
| `ogre_ch01_01_futur_fr` | Team Ogre Attacks! FR (`CFGSystemLanguage` 2) | idem | `mr88b41` Futur - Rue | ne se charge qu'en français (C14) |
