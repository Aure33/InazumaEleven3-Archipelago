# Inazuma Eleven 3 (DS) → Archipelago

## But
Ajouter *Inazuma Eleven 3 : Sekai e no Chousen!!* (Nintendo DS, Level-5, 2010-2011, **sorti au Japon seulement**) à
Archipelago, avec ses trois versions : **Spark**, **Bomber** et **The Ogre**. On utilise le client BizHawk générique,
sans modifier la ROM : un client Python lit et écrit la mémoire du jeu.

C'est le **5e jeu** de l'utilisateur. Les quatre premiers sont faits et servent de modèles :
- **`~/Coding/ArchipelagoRom/InazumaEleven2-Archipelago`** (IE2) : le modèle le plus proche (même moteur, deux
  versions dans un seul world, cartes en paquet comme The Ogre). v0.2.0.
- **`~/Coding/ArchipelagoRom/InazumaEleven-Archipelago`** (IE1) : le premier, le plus complet en options. v0.15.0.
- `~/Coding/ArchipelagoRom/DragonBallZAttackoftheSaiyans-Archipelago` (AotS) et
  `~/Coding/ArchipelagoRom/DragonBallZSupersonicWarriors2-Archipelago` : RPG / combats.

**Lire [research/lecons_ie1_ie2.md](research/lecons_ie1_ie2.md) avant toute recherche** : ce qui a marché, ce qui a
coûté du temps, et (§8) la liste des fonctions qu'IE3 doit avoir. Pour le détail, aller voir dans IE1 et IE2 : leur
journal `research/decisions.md`, leur carte mémoire `research/ram_map.md`, leur code (`worlds/`, `research/scripts/`,
`tools/`). **Ne pas les modifier** : ils ont leurs propres conversations.

Premier regard sur les ROM : [research/etude_rom.md](research/etude_rom.md). Décisions :
[research/decisions.md](research/decisions.md).

## Utilisateur
- Développeur Python à l'aise (Git, tests, CI). **Débutant** sur Archipelago, la rétro-ingénierie, la mémoire DS et
  le Lua.
- Explications **courtes et simples, en français**. Un mot technique est défini en une phrase la première fois.
- Veut que Claude fasse le maximum lui-même : le jeu est piloté par la télécommande BizHawk. Ne lui parler que de ce
  qui le concerne. Quand il doit agir : instructions numérotées, puis attendre son retour.
- Étapes découpées selon un **résultat testable**, jamais selon une durée.
- **L'anglais d'abord** (il l'a redit plusieurs fois sur IE1) ; il joue lui-même en français. Pour IE3, aucune ROM
  officielle n'est en anglais : le choix de la langue est **sa décision** (D7, issue #2).
- Il vérifie lui-même le Discord d'Archipelago avant chaque nouveau jeu : partir du principe qu'aucun Inazuma n'y
  existe, ne pas le lui demander (D9).
- Il joue en multijoueur avec des amis : c'est souvent un ami qui génère et héberge la partie (archipelago.gg). Un
  testeur lui fait des retours, qu'il transmet.
- Il décide de **chaque publication** (release) : proposer, puis attendre son « oui ».

## État actuel
- 2026-12-11 : projet créé par la conversation d'IE1 (issue #1). Les 3 ROM sont lues et copiées dans le dossier de
  recherche. Premier regard fait (C1–C4) : même moteur qu'IE1 / IE2, les outils de lecture marchent ; Spark et Bomber
  ≈ le même jeu ; The Ogre à part ; **texte japonais**.
  - En place : gestion de projet (kanban n° 5, jalons M0–M8, issues #2 à #17), CI, outils de recherche repris d'IE2,
    skills, `research/lecons_ie1_ie2.md`.
  - **À faire d'abord** : #2 (langue, ROM principale, The Ogre : décision de l'utilisateur, à préparer par une courte
    étude) et #3 (étude de faisabilité). Rien n'est encore vu en jeu.

## Gestion de projet
- Kanban : <https://github.com/users/Aure33/projects/5>.
  - Projet n° 5, id `PVT_kwHOBm9efc4BvgpN`.
  - Champ Status `PVTSSF_lAHOBm9efc4BvgpNzhtgllM` : Backlog `2333fd28`, Ready `9fa8ca00`, In progress `611ba604`,
    In review `384bc433`, Done `4cdd13b3`.
  - Le n° 3 est celui d'IE1, le n° 4 celui d'IE2. Les n° 1 et 2 (« untitled ») ne sont pas à nous : n'y pas toucher.
- Méthode ([CONTRIBUTING.md](CONTRIBUTING.md)) : **une issue → une branche `<type>/<n>-<slug>` → une PR « Closes
  #n »**. Claude fusionne en squash quand les tests sont verts et la liste « Done when » cochée (cocher les cases du
  corps de l'issue avec `gh api -X PATCH repos/Aure33/InazumaEleven3-Archipelago/issues/<n> -f body=…`).
- Tenir le kanban à jour avec `gh project item-edit` : In progress au début, In review à l'ouverture de la PR, Done
  après la fusion. Une nouvelle issue est ajoutée au projet avec `gh project item-add 5 --owner Aure33 --url <url>`.
- Une issue `needs-user` attend l'utilisateur.
- Labels `version: all` / `version: specific` : est-ce que ça diffère entre Spark, Bomber et The Ogre ? `area:
  language` : texte japonais, noms, traductions.
- Langues : anglais pour les issues, jalons, PR, `ROADMAP.md`, `CONTRIBUTING.md` et `CHANGELOG.md` ; français pour
  `research/` et ce fichier. Chaque changement visible par les joueurs va dans `## Unreleased` du `CHANGELOG.md`.
- Commits terminés par « Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com> » ; corps des PR terminé par
  « 🤖 Generated with [Claude Code](https://claude.com/claude-code) ».
- `gh pr edit` échoue sur ce compte (erreur des « Projects classic ») : modifier le corps d'une PR avec
  `gh api -X PATCH repos/Aure33/InazumaEleven3-Archipelago/pulls/<n> -f body=…`.
- Releases :
  - pré-version `dev` reconstruite à chaque push sur `main`, dès que `worlds/inazuma_eleven_3` existe ;
  - stable = tag `vX.Y.Z` égal à `world_version` (procédure : skill `release`), **seulement quand l'utilisateur le
    demande**.
- Avant un commit :
  - `tools/check_no_game_files.sh` ;
  - `uvx ruff check research tools` ;
  - `research/.venv/bin/python -m pytest -q research/tests` ;
  - plus tard, les tests du world et `tools/mass_seeds.py` (à reprendre d'IE2 au jalon M3).
- Le dépôt GitHub est **privé**. S'il devient public un jour : aucun chemin personnel, adresse de room, nom de joueur
  ou adresse mail dans les issues et commits.

## Environnement
| Élément | Emplacement |
|---|---|
| Ce dépôt | `~/Coding/ArchipelagoRom/InazumaEleven3-Archipelago` (WSL2 Ubuntu 24.04), GitHub `Aure33/InazumaEleven3-Archipelago` (privé) |
| Archipelago (sources, venv) | `~/Coding/ArchipelagoRom/Archipelago` (tag `0.6.8`, `.venv`, Python 3.12), partagé avec IE1 / IE2 : le world y sera relié par un lien symbolique (`worlds/inazuma_eleven_3`, masqué par `.git/info/exclude` du clone) |
| Archipelago de l'utilisateur (Windows) | `C:\ProgramData\Archipelago` (`custom_worlds\`, `Players\`, `output\`) : **le sien**. N'y toucher que s'il le demande, et jamais pendant que son BizHawk Client est ouvert |
| Archipelago de Claude (Windows) | `C:\Users\aurej\archipelago\Archipelago-research` : copie 0.6.8 pour les essais réels, partagée avec IE1 / IE2 ; son `host.yaml` est à Claude |
| BizHawk de l'utilisateur | `C:\Users\aurej\Downloads\BizHawk-2.11.1-win-x64\EmuHawk.exe` : **le sien**, n'y pas toucher |
| BizHawk de recherche (à Claude) | `C:\Users\aurej\archipelago\BizHawk-research\EmuHawk.exe`, **partagé avec IE1 et IE2**. Stylet détaché de la souris, horloge du DS fixée au 2010-01-01 (IE1 C36, C37, D29) : ne pas changer ces réglages. Ses SaveRAM et états portent le nom du jeu, donc les jeux ne se mélangent pas |
| PopTracker de Claude | `C:\Users\aurej\archipelago\PopTracker-research\poptracker.exe` (prêté à l'utilisateur : sauvegarder puis remettre sa config, skill `live-test`) |
| melonDS | `C:\Users\aurej\Downloads\melonDS.exe` : à l'utilisateur, **ne pas y toucher**, ni à ses sauvegardes |
| ROM de l'utilisateur | `D:\Rom DS\Inazuma Eleven 3 - Sekai e no Chousen!! - Spark (Japan).nds`, `… - Bomber (Japan).nds`, `… - The Ogre (Japan).nds` : **jamais dans Git**, **lecture seule**, ne jamais toucher à ses sauvegardes |
| Dossier de recherche (Windows) | `C:\Users\aurej\archipelago\ie3_research\` (chemin WSL dans `research/scripts/paths.py` ; autre PC : variable `IE3_RESEARCH_DIR`). Contient les copies de Claude des 3 ROM (`ie3_spark.nds`, `ie3_bomber.nds`, `ie3_ogre.nds`), `remote.lua`, `trace.lua`, `trace_session.luases`, `restart_research.ps1`, `winshot.ps1`, et les dossiers `remote/` (ordres, captures), `dumps/` (photos de la mémoire), `states/` (états nommés) |
| Outils Python de recherche | `research/.venv` de ce dépôt (`python3 -m venv research/.venv && research/.venv/bin/pip install -r research/requirements.txt`), déjà créé |

BizHawk et son script Lua tournent sous **Windows**, comme le BizHawk Client : il ne parle au script que par
`localhost` côté Windows. Le code, les tests et la génération se font dans WSL.

**Lancer BizHawk pour la recherche** (`-Rom ie3_bomber.nds` / `ie3_ogre.nds` pour une autre version ;
`-Lua C:\Users\aurej\archipelago\ie3_research\trace_session.luases` pour la télécommande + le traçage) :
```
powershell.exe -ExecutionPolicy Bypass -File C:\Users\aurej\archipelago\ie3_research\restart_research.ps1
```
Ce script ne ferme que les EmuHawk de recherche qui jouent une ROM d'`ie3_research` : celui d'IE1 ou d'IE2 (même
BizHawk, autres conversations) reste ouvert. Deux EmuHawk de recherche peuvent tourner ensemble, mais **un seul peut
parler au BizHawk Client** (port 43055) : avant un essai réel, vérifier qu'aucun autre essai ne tourne.

On le pilote ensuite avec `python3 research/scripts/remote.py "shot ecran" "read <offset hex> <octets>"`.
- Ordres : `press`, `wait`, `shot`, `dump`, `read`, `write`, `save`, `load`, `touch`, `swipe`, `buttons`, `frame`,
  `speed`, `saveram`, `reboot`.
- `read` / `write` prennent un **offset « Main RAM »** (sans `02`). `trace.py` prend une **adresse DS** (avec `02`).
  `write` veut des octets séparés par des espaces.
- **Jamais deux `remote.py` en même temps** (même fichier d'ordres).
- Les `.lua`, `.ps1` de `research/scripts/` sont recopiés dans `ie3_research\` : BizHawk et PowerShell lisent ces
  copies. Après une modification, recopier.
- La ROM de travail des scripts Python se choisit avec `IE3_ROM=spark|bomber|ogre` (`spark` par défaut, provisoire).

## Sécurité (règles absolues, apprises sur les 4 jeux précédents)
- L'utilisateur joue sur le même PC. **Ne jamais lancer d'essai pendant qu'il joue** : le lui demander. Un accord
  donné plus tôt ne vaut pas pour l'essai suivant.
- **Avant tout essai réel, vérifier qu'aucun BizHawk Client ni Launcher de l'utilisateur
  (`C:\ProgramData\Archipelago`) n'est ouvert** (`Get-CimInstance Win32_Process`). Sinon il se branche sur le BizHawk
  de Claude (port 43055) et se déconnecte de sa room. C'est arrivé sur IE1 le 2026-12-04.
- Ne fermer que ses propres processus : par PID, après avoir vérifié leur ligne de commande.
- Ne remplacer un apworld de `custom_worlds` que BizHawk Client fermé.
- Pas de souris ni de clavier de l'utilisateur sans son accord. Tout passe par la télécommande Lua et la mémoire.
- **Copier la SaveRAM de recherche d'IE3 avant un essai et la remettre après** : charger un état réécrit la SaveRAM.
- Jamais de ROM, de sauvegarde, d'état de sauvegarde, de photo de la mémoire ni de fichier extrait de la ROM dans le
  dépôt. Les nombres et les noms tirés de la ROM sont permis, avec leur source.
- L'adresse mail de l'utilisateur est privée.
- Éviter les commandes `rm` que le contrôle de sécurité refuse : écrire plutôt dans un dossier neuf.
- L'ordinateur peut s'éteindre au milieu d'un travail (minuteur de l'utilisateur) : au retour, vérifier ce qui tourne
  encore, remettre la SaveRAM de recherche, reprendre.

## Méthode de travail (ce qui a été le plus productif sur IE1 et IE2)
1. **Lire la ROM d'abord** : les fichiers et tables avec ndspy, les scripts SSD (`ssd.py`), et le code ARM avec
   capstone (`rom_find.py arm`). La plupart des adresses mémoire d'IE1 et d'IE2 ont été trouvées dans le code avant
   tout essai.
2. **Vérifier en jeu** avec la télécommande, sur les états de Claude : photos avant / après (skill `ram-diff`),
   **traçage des écritures** (qui écrit la valeur, et quand), puis écriture en mémoire pour confirmer. Une valeur
   d'« état » (match, scène) se valide par traçage et avec des cas serrés (score 0-1), pas seulement par des photos
   (IE1 C81 : le DeathLink a lu le mauvais octet pendant 7 versions).
3. **Noter** chaque fait avec sa source :
   - `research/decisions.md` : C = constat, D = décision ;
   - `research/ram_map.md` : adresses, avec un statut ✅ après 2 essais.
   Pas d'invention : une donnée sans source est marquée « hypothèse ».
4. **Faire les versions ensemble** : chaque constat est vérifié sur la ROM principale, puis sur les autres (même
   adresse ? décalage ?), dès le jalon M2.
5. **Jouer toute l'histoire tôt** avec la télécommande (`play.py` d'IE1 / IE2 à reprendre), un état nommé par étape :
   c'est ce qui donne les vraies étapes, les défaites imposées et les objets clés.
6. **Essai réel avec le vrai client** avant chaque fusion d'une fonction du client (skill `live-test`), et un faux
   2e joueur pour le DeathLink (`tools/friend.py`).
7. Skills du dépôt : `ram-diff` (adresse mémoire), `rom-explore` (lire la ROM), `live-test` (essai réel
   Archipelago), `release` (publier).
8. Ne pas lancer de sous-agent sans que l'utilisateur le demande.

## Conventions
- Langues : code, noms d'objets et de lieux, docs du world en **anglais** ; recherche, journal et ce fichier en
  **français**. Source des noms anglais : à décider dans #2 (versions 3DS européennes, traduction de fans, ou
  transcription), toujours citée.
- World à créer dans `worlds/inazuma_eleven_3/`, nom du jeu **`Inazuma Eleven 3`** (D2). Imports internes relatifs,
  imports d'Archipelago absolus. Python typé, style Archipelago (`docs/style.md` du clone). Toutes les adresses
  mémoire dans `ram.py`, commentées.
- Noms d'options **identiques à IE1 / IE2** quand le sens est le même (`goal`, `goal_chapter`,
  `progressive_chapters`, `friendly_matches`, `friendly_match_grades`, `challenge_wins`, `recruits`, `shop_checks`,
  `exp_multiplier`, `death_link_penalty`…).
- Vérifier l'API dans le clone 0.6.8 d'Archipelago, pas de mémoire.
- Projets tiers sans licence (randomizers, traductions de fans) : lire pour apprendre, ne pas copier de code ni de
  données sans accord, revérifier les données.
- À chaque étape terminée : mettre à jour ce fichier (« État actuel ») et `research/`.
- Rapports à l'utilisateur : en français, courts, ce qui est fait / vérifié / pas vérifié, et la question à lui poser
  en dernier, dans son propre paragraphe.
