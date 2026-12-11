# Journal des décisions

Format : numéro — décision ou constat — raison. Les plus récentes en bas. « D » = décision, « C » = constat.
Les numéros d'IE1 et d'IE2 sont cités « IE1 Cn » / « IE2 Cn » (journaux
`~/Coding/ArchipelagoRom/InazumaEleven-Archipelago/research/decisions.md` et
`~/Coding/ArchipelagoRom/InazumaEleven2-Archipelago/research/decisions.md`).

## 2026-12-11 — Création du projet (issue #1, par la conversation d'IE1)

| # | Décision / constat | Raison |
|---|---|---|
| C1 | **3 ROM japonaises**, révision 0 : Spark `BE8J`, Bomber `BEZJ`, The Ogre `BOEJ` ; titre interne `INAZUMA11` ; empreintes dans [etude_rom.md](etude_rom.md). Aucune version européenne sur DS | Lecture des ROM de l'utilisateur (`D:\Rom DS`), copiées dans `ie3_research\` |
| C2 | **Spark et Bomber ont les mêmes fichiers**, seul `INAZUMA.INI` diffère (`IZ_TYPE` 0 / 1) ; données propres en paires `B` / `F` ; ARM9 de même taille (2 041 octets différents), overlay 15 différent. **The Ogre** : 1 852 fichiers au lieu de 3 805, cartes en paquet `mr.pkb` (format à comprendre), ARM9 plus court (620 216 octets), 133 overlays, chapitre « prologue » `eve31120000` en plus | Comparaison des fichiers et du code décompressé (ndspy) |
| C3 | **Texte japonais** en Shift-JIS, furigana `[漢字/かな]`, pas de dossier de langue (`logic/item.STR`, `script/eve.pkb`) | Lecture de la ROM |
| C4 | **Les scripts SSD ont le format d'IE1 / IE2** : `ssd.py` lit 3 356 (Spark) et 3 618 (The Ogre) scripts sans erreur ; commandes connues présentes. Débuts de chapitre `eve31010000` … `eve31110000`. `treasurebox.dat` = 16 400 octets comme IE2. **`evet.pkb` (textes des événements) n'est pas compressé en LZ10** dans IE3 (il l'était dans IE2) : `rom_find.pack` lit les deux | Lecture de la ROM |
| D1 | Archipelago **0.6.8**, BizHawk 2.11.1 (cœur melonDS), client BizHawk générique, **ROM non modifiée** ; fichier de lancement `.apie3` (patch vide, IE1 D50) dès le jalon M4 | Même environnement qu'IE1 et IE2, qui a marché |
| D2 | Dossier du world `worlds/inazuma_eleven_3`, nom du jeu **`Inazuma Eleven 3`** | Comme IE1 / IE2 |
| D3 | Gestion de projet **identique à IE1 / IE2** : une issue → une branche `<type>/<n>-<slug>` → une PR « Closes #n », squash, fusion par Claude quand les tests sont verts ; kanban n° 5 ; anglais pour GitHub, français pour `research/` et `CLAUDE.md` ; labels d'IE2, avec `version: all` / `version: specific` et `area: language` | Méthode jugée très productive par l'utilisateur |
| D4 | Releases : pré-version `dev` à chaque push sur `main` (dès que le world existe), versions stables par tag `vX.Y.Z` = `world_version` ; `0.x` jusqu'à la première partie à plusieurs, puis `1.0.0` ; **une seule première version quand toute l'histoire marche** (IE2 D40) | Comme IE1 / IE2 |
| D5 | Jalons (voir `ROADMAP.md`) : M0 gestion de projet ; M1 langue, données de la ROM, étude de faisabilité ; M2 carte mémoire (dont les adresses des autres versions) ; M3 world minimal ; M4 client minimal + `.apie3` ; M5 toute l'histoire ; M6 pack PopTracker (pastilles sur les mini-cartes dès le départ) ; M7 options (les mêmes qu'IE1 / IE2, [lecons_ie1_ie2.md](lecons_ie1_ie2.md) §8) ; M8 première partie à plusieurs (1.0.0) | Ordre d'IE2, avec la question de la langue en tête |
| D6 | Outils de recherche repris d'IE2 (`remote.lua`, `remote.py`, `ram_diff.py`, `trace.lua`, `trace.py`, `ssd.py`, `rom_find.py`, `rom_text.py`, `restart_research.ps1`, `winshot.ps1`) avec les chemins `ie3_research` ; `paths.py` connaît les 3 ROM (`IE3_ROM`) ; `rom_text` lit le japonais par défaut. Les outils propres aux adresses (`play.py`, `where.py`, `crawl.py`, `build_world_data.py`, `extract_rom_data.py`, `story_steps.py`, `minimap.py`…) sont à reprendre d'IE2 quand on en a besoin | Ne pas réécrire ce qui marche ; ne pas emporter d'adresses fausses |
| D7 | **La langue jouée, la ROM principale et la prise en charge de The Ogre ne sont pas décidées** : l'étude les propose, l'utilisateur choisit (issue `needs-user`). En attendant, la recherche se fait sur **Spark** (`IE3_ROM=spark`, provisoire) | L'utilisateur veut l'anglais d'abord et joue en français ; aucune ROM officielle n'est en anglais |
| D8 | Périmètre (lieux, objets, objectif, options) **pas encore décidé** : l'étude de faisabilité le propose, l'utilisateur le valide. Objectif demandé : **les mêmes fonctions qu'IE1 et IE2** (§8 de [lecons_ie1_ie2.md](lecons_ie1_ie2.md)) | Demande de l'utilisateur (2026-12-11) |
| D9 | Partir du principe qu'**aucun jeu Inazuma Eleven 3 n'existe dans Archipelago** ; l'utilisateur vérifie lui-même le Discord avant chaque jeu : ne pas le lui demander | Habitude de l'utilisateur (IE2 D9) |
