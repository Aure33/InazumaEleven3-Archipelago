# Inazuma Eleven 3 (3DS, version européenne) → Archipelago

## But
Ajouter *Inazuma Eleven 3* à Archipelago **dans sa version 3DS européenne** (Level-5, 2013-2014, anglais, français,
allemand). On commence par **Team Ogre Attacks!** (FR : *Les Ogres attaquent !*), le seul jeu que l'utilisateur a
copié depuis sa cartouche (D10). On utilise le client BizHawk générique et le **cœur 3DS de BizHawk** (*Encore*), sans
modifier la ROM : un client Python lit et écrit la mémoire du jeu.

> **Attention : on travaille sur le jeu 3DS, pas sur le jeu DS.** Les trois ROM DS japonaises (Spark, Bomber, The
> Ogre, C1–C4) ne servent **que de référence** : même histoire, mêmes formats de données d'origine, outils d'IE1 / IE2
> qui marchent dessus (D11). Aucune adresse mémoire, aucun outil DS (`ndspy`, domaine « Main RAM », adresses
> `0x02…`) ne vaut pour la 3DS sans revérification. C'est le **premier jeu 3DS** du projet : la plateforme elle-même
> est à étudier d'abord (issue #18).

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
- Développeur Python à l'aise (Git, tests, CI). **Débutant** sur Archipelago, la rétro-ingénierie, la mémoire DS /
  3DS et le Lua.
- Explications **courtes et simples, en français**. Un mot technique est défini en une phrase la première fois.
- Veut que Claude fasse le maximum lui-même : le jeu est piloté par la télécommande BizHawk. Ne lui parler que de ce
  qui le concerne. Quand il doit agir : instructions numérotées, puis attendre son retour.
- Étapes découpées selon un **résultat testable**, jamais selon une durée.
- **L'anglais d'abord** (il l'a redit plusieurs fois sur IE1) ; il joue lui-même en français. La ROM 3DS européenne
  contient les deux langues (et l'allemand) : l'anglais est la langue principale du world, le français la seconde
  (D12).
- Il a sa 3DS et ses cartouches : il sait faire une copie (GodMode9, fichier `.3ds` décrypté). Pour une autre
  version (*Lightning Bolt*, *Bomb Blast*), la lui demander.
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
- 2026-12-12 : **changement de plateforme** (#2 fermée, D10–D13) : l'utilisateur a copié sa cartouche 3DS européenne
  *Team Ogre Attacks!* (`AXGP`, anglais / français / allemand, décryptée). On fait le world sur ce jeu 3DS ; les ROM
  DS japonaises deviennent une référence. Premier regard sur le fichier 3DS (C5–C6) : RomFS de 1 723 fichiers, presque
  toutes les données dans une archive Level-5 `archive_op.fa` (format `B123`), code dans `.code` et des modules `.cro`.
  - **À faire d'abord** : #18 (BizHawk lance-t-il le jeu ? domaines mémoire, télécommande Lua, états, traçage,
    adresses stables ?), puis #3 (étude de faisabilité, refaite pour la 3DS) et #4 (lire `archive_op.fa`).
- 2026-12-12 : **#4 fait** (C7–C9, D14) : `ctr.py` (image 3DS), `level5.py` (archive `B123`, fiches brouillées),
  `rom3ds.py` (fichiers par langue), `research/rom_names.md` (noms anglais et français). Les fichiers `data_iz` du DS
  sont dans l'archive, mêmes formats : les outils DS (`ssd.py`, lecteurs d'IE2) servent tels quels.
- 2026-12-12 : **#18 fait** (C10–C15, D15–D16) : le jeu tourne dans le BizHawk de recherche à pleine vitesse ;
  télécommande sur le domaine `FCRAM` (lecture, écriture, stylet, états, photos) ; **pas de traçage** sur ce cœur
  (remplacé par `watch`) ; **adresses stables** après redémarrage complet et en français ; code de carte en cours à
  FCRAM 0x72DF008 / 0x72DF3B8 (🟡) ; le connecteur Archipelago se branche (système `3DS`).
- 2026-12-12 : **#3 fait**, étude de faisabilité validée (D17–D21) : v1 = coffres, matchs, fins de chapitre, dons ;
  fin de l'histoire ; un world pour les 3 versions (Ogre d'abord) ; les 3 cartouches ont le même module (C16) ;
  356 coffres posés (C17).
  - Nuit du 2026-12-12 : travail seul, journal [research/nuit_2026-12-12.md](research/nuit_2026-12-12.md).
  - **#5 fait** : coffres posés, lieux, chapitres (hypothèse avec source, C18, C19, D22).
  - **#6 fait** : cartes de région = voyages (progression), tickets = équipes de compétition, 4 portes à clé (C20,
    C21, D23).
  - **#7 fait** : carte générale (24 régions, ouvertures), chapitre des cartes par le graphe (C22, C23, D24).
  - **#8 fait** : `story_flow.md` (matchs, fin = Little Gigantes, après-jeu jusqu'à Team Ogre, C24, D25).
  - **#9 fait** : étape de l'histoire à FCRAM 0x72D5018 ✅ (C25) ; l'ouverture dans le futur = chapitre 1.
  - **#10 en partie, #11 fait** : inventaire, points, compteur libre, scène ✅ ; mêmes adresses en français et dans
    les 3 versions (C26, C27).
  - **#12 fait** : world minimal (`worlds/inazuma_eleven_3`, données par `build_world_data.py`, D28), lié au clone
    d'Archipelago (`.git/info/exclude`).
  - **#13 en partie** : client minimal essayé en réel (C28, D29) ; `.apie3` fait (D31, patch vide qui copie la ROM de 2 Gio, choix de l'utilisateur).
  - **#14 en partie** : 200 seeds sur 200, essai réel jusqu'à l'objectif du chapitre 10 en écrivant l'étape de l'histoire (C29) ; l'histoire n'est pas encore jouée pour de vrai.
  - **Mark débloqué** (C34) : histoire jouée pour de vrai jusqu'à l'étape 10500, match 36 gagné (`minimap.py`).
  - **#16 en cours** : expérience trouvée (FCRAM 0x12BFF80 + 0x6C × joueur, niveau à +0x4A, C35) ; option
    `exp_multiplier` faite et essayée (C36, C37, D32 ; pas vue sur un vrai match). Le cœur Encore garde le code
    traduit : toute modification de code doit précéder la 1re exécution (C37).
  - **Vrai coffre, coffre hors ligne, français et *Bomb Blast* vus en réel** (C39–C41, `walk.py`) : les quatre
    points du jalon M4 sont vérifiés.
  - **Fait aussi** (2026-12-13, travail seul) : `.apie3` réparé et essayé, les trois cartouches essayées avec le
    client (C42, C43, #13 fini) ; option `shop_checks` faite et essayée (C44, D33, sans renommage des articles).
  - **Match en mémoire** (C45, C46) : chrono, notre score et fin du match trouvés ; score adverse pas encore ;
    `exp_multiplier` vu sur un vrai match. Match 36 rejouable à l'identique depuis `ogre_ch01_04_match36` ; chrono écrit à
    15:00 → « You lost! » (C49).
  - **Pack PopTracker** : onglet « Shops » (C48), essayé avec un serveur local.
  - Carte en cours vérifiée (C50) ; un vrai coffre ouvert sur une 2e carte, numéro conforme (C51).
  - **Ordre demandé** (D34, 2026-12-13) : tout ce qui concerne le jeu d'abord, **le DeathLink (#47) en dernier**.
  - **Histoire jouée au pilote** (`play.py`, `triggers.py`, C52–C54) : chapitres 1 et 2 finis, chapitre 3 jusqu'à
    « recruter Direm » (étape 30700, état `ogre_ch03_05_30700_direm`, C55). Une scène sautée en écrivant l'étape (20550 → 20600, gardien non
    résolu, C53).
  - **Dons de l'histoire** (#46, C56) : 11 lieux, reprise des objets mélangés par le client ; White boots essayées en
    réel (C57), les autres dons pas vus.
  - **`progressive_chapters`** (#45, C58) : codé et testé pour les ch. 2 à 6, désactivé par défaut ; attentes des
    ch. 2 et 3 essayées en réel (C59), ch. 4 (40200, C61) et ch. 5 (50200, C63)
    et ch. 6 (60200, C65) vues à la télécommande seulement ; retour au Japon depuis Liocott vérifié ; ch. 7 à 10 à faire.
  - **Histoire, 2026-12-14** (#14, C64, C65) : chapitre 5 fini, chapitre 6 jusqu'à l'étape 60300 (état
    `ogre_ch06_04_suite`, `mr22b02`) ; parcours d'entraînement de Liocott sauté (52200 écrite).
  - **Histoire, nuit du 13 au 14** (#14, C60, C61) : chapitre 3 fini, chapitre 4 joué jusqu'à l'étape 40800 (état
    `ogre_ch04_07_suite`, `mr02b05`).
  - **Histoire, 2026-12-14, suite** (#14, C66) : chapitre 6 jusqu'à l'étape 61800, devant le match contre l'Argentine
    (`ogre_ch06_18_stade`) ; il ne se gagne pas en écrivant le score.
  - **Histoire, 2026-12-15** (#14, C67) : match contre l’Argentine **joué et gagné** (but d’Axel avec Grand Fire),
    chapitre 6 fini, chapitre 7 commencé (étape 70200, état `ogre_ch07_01_70200`, équipe renforcée). Claude joue les
    matchs lui-même (`freeze on`, lignes au stylet, C67) : ne pas le demander à l’utilisateur.
  - **Histoire, 2026-12-15, suite** (#14, #45, C68, C69) : attente du chapitre 7 (étape 70200) ajoutée et vérifiée ;
    chapitre 7 fini (match 13 contre Unicorn et match 38 passés en écrivant le score, C70, C71), chapitre 8 commencé : attente du ch. 8 à l'étape 80200 (entrée du stade de l'île Hydra, le monsieur n'apparaît qu'au rechargement de la carte, C72) ; chapitre 8 joué jusqu'à l'étape 81000, à l'entrée du stade Condor (état `ogre_ch08_17_condor_entree`, C73 ; match 27 contre Team Ogre passé en écrivant le score).
  - **Histoire, 2026-12-21** (#14, #45, C74) : tour du stade Condor montée, match 14 contre Orpheus gagné (score écrit), chapitre 8
    fini ; **attente du chapitre 9 à l'étape 90200** (dortoir japonais, vérifiée à la télécommande). Puis
    chapitre 9 fini (match 16 contre The Kingdom, score écrit ; étape 90700 sautée) et **attente du chapitre 10 à l'étape 100200**
    (C75) : les neuf attentes sont codées. État `ogre_ch10_02_100300`. Toutes essayées avec le
    client (C76), option **activée par défaut** (D19).
  - **Histoire finie, 2026-12-22** (#14, C77) : chapitre 10 joué jusqu'au générique (matchs 40, 41, 42, 15, 17 et 25), partie
    reprise à l'étape 110200 (état `ogre_ch11_01_110200`) ; dons du ch. 10 lus en mémoire. Vraie fin essayée avec le
    client, objectif envoyé (C79) : #14 fini. Cinq matchs ajoutés aux lieux, Team Zoolan envoyé
    par le client (#77, C80).
  - **#48 fait** (C81) : parcours de compétition lus et trouvés en mémoire ([research/matchs_amicaux.md](research/matchs_amicaux.md)) ;
    victoires et notes vues en jeu (C82), options `friendly_matches` et `friendly_match_grades` codées pour 5 équipes (D35),
    essayées avec le vrai client (C83). `state_ram.py` lit la mémoire d'un état sauvegardé sans BizHawk.
  - **#49 commencé** (C84, D36) : compteurs de Défis trouvés dans les états sauvegardés, option `challenge_wins` codée (paliers
    d'IE1 / IE2) ; essayé avec le client (C94).
  - **#50 commencé** (C85, D37) : table des joueurs recrutés trouvée dans les états sauvegardés, carte des connexions lue
    (`network.py`), options `recruits` et `special_recruits` codées ; essayé avec le client (C94).
  - **#51 commencé** (C86, D38) : le message d'un coffre annonce l'objet Archipelago (`chest_text.py`), les boutiques
    dans le journal du client ; vu en jeu (C94).
  - **Accès corrigés** (#85 fusionné, C87, D39, D40) : chaque point de la carte générale s'ouvre à part ; 50 coffres et 6
    boutiques redatés, paliers de recrues aussi.
  - **#81 codé** (C88, D41) : capitaines et Team D, option `friendly_match_extra_teams` ; essayé (C94).
  - **Mini-cartes du pack PopTracker faites** (#15, C89, D42 ; `minimaps.py`, `minimap_tool.py`) ; pack essayé sur les trois versions (C94).
  - **#89 codé** (C90, D43) : option `goal: team_ogre` (quête d'après la fin, *Team Ogre Attacks!* seulement) ; jouée jusqu'à l'objectif (C94).
  - **#91 codé** (C91, D44) : *Bomb Blast* et *Lightning Bolt* ont d'autres coffres, boutiques et capitaines ; le client suit la cartouche (`releases.py`) ; essayé avec *Bomb Blast* (C94).
  - **#47 codé** (C92, D45) : DeathLink (`death.py`, options `death_link` et `death_link_penalty`, `tools/friend.py`) ; **essayé dans les deux sens** avec un faux 2e joueur (C93, C94 : la fuite d'un Défi n'envoie plus rien).
  - **Tout est fusionné, #16 fermée** (2026-12-22, D47) : liste d'options validée par l'utilisateur
    ([research/options.md](research/options.md)).
  - **#17, partie de Claude finie** (2026-12-23, C95–C103) : partie complète avec *Inazuma Eleven Strikers* comme 2e jeu, d'une
    nouvelle partie au générique, les deux objectifs envoyés, sauvegarde et rechargement sans perte. Trois erreurs
    trouvées et corrigées : entrées fermées de Raimon (#95, D48), marchandise des boutiques (#99, C98), mort renvoyée
    après une finale perdue à cause d'une mort reçue (#101, C99). **Il faut une seed neuve.**
  - **Retours d'un testeur, 2026-12-28** (#107, #108, C104, C105, D50) : le client dit où aller quand un chapitre s'ouvre ; dans une
    boutique, chaque article porte le nom de ce qu'il envoie. Publié dans la `dev`.
  - **#111 codé** (2026-12-29, C106, D51) : option `captain_chests`, 31 coffres derrière un capitaine (Hokkaido, Kyoto, Ehime, gare
    d'Inazuma, Umbrella, Royal Academy) ; essayé en jeu avec
    le vrai client : Brainwashing battu, Hokkaido ouvert, ses 12 coffres envoyés (C107).
  - **À faire ensuite** : #17, la partie de l'utilisateur avec ses amis, puis v1.0.0 avec son accord ; #10 :
    il ne reste que des adresses que le client n'utilise pas.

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
- Labels `version: all` / `version: specific` : est-ce que ça diffère entre les versions 3DS (*Team Ogre Attacks!*,
  plus tard peut-être *Lightning Bolt* / *Bomb Blast*) ? `area: language` : anglais / français / allemand, noms.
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
- **Pack PopTracker avec mini-cartes** (D49, #105) : après chaque push sur `main` (la CI refait la `dev` avec des cases
  grises) et après chaque version stable, lancer `tools/release_pack.sh dev` (ou `vX.Y.Z`). Jamais d'image dans Git.
- Avant un commit :
  - `tools/check_no_game_files.sh` ;
  - `uvx ruff check research tools` ;
  - `research/.venv/bin/python -m pytest -q research/tests` ;
  - tests du world : `cd ~/Coding/ArchipelagoRom/Archipelago && AP_TEST_WORLDS=inazuma_eleven_3 .venv/bin/python -m pytest -q
    worlds/inazuma_eleven_3/test test/general` ;
  - `research/.venv/bin/python research/scripts/build_world_data.py --check`, `build_other_releases.py --check` et `python3 tools/mass_seeds.py --count 60` ;
  - pack PopTracker, avec le Python du clone d'Archipelago : `tools/build_poptracker.py` puis `tools/check_poptracker.py`.
- Le dépôt GitHub est **public** depuis le 2026-12-23 (historique réécrit ce jour-là) : **aucun** chemin personnel, adresse
  de room, nom de joueur ou adresse mail dans les fichiers, issues, PR et commits. Auteur des commits : l'adresse
  `noreply` de GitHub (`git config user.email` du dépôt).
- Dans ce fichier et les skills, `C:\Users\me` et `D:\ROMs` remplacent les vrais dossiers, notés dans
  `CLAUDE.local.md` (hors de Git).

## Environnement
| Élément | Emplacement |
|---|---|
| Ce dépôt | `~/Coding/ArchipelagoRom/InazumaEleven3-Archipelago` (WSL2 Ubuntu 24.04), GitHub `Aure33/InazumaEleven3-Archipelago` (public) |
| Archipelago (sources, venv) | `~/Coding/ArchipelagoRom/Archipelago` (tag `0.6.8`, `.venv`, Python 3.12), partagé avec IE1 / IE2 : le world y sera relié par un lien symbolique (`worlds/inazuma_eleven_3`, masqué par `.git/info/exclude` du clone) |
| Archipelago de l'utilisateur (Windows) | `C:\ProgramData\Archipelago` (`custom_worlds\`, `Players\`, `output\`) : **le sien**. N'y toucher que s'il le demande, et jamais pendant que son BizHawk Client est ouvert |
| Archipelago de Claude (Windows) | `C:\Users\me\archipelago\Archipelago-research` : copie 0.6.8 pour les essais réels, partagée avec IE1 / IE2 ; son `host.yaml` est à Claude |
| BizHawk de l'utilisateur | `C:\Users\me\Downloads\BizHawk-2.11.1-win-x64\EmuHawk.exe` : **le sien**, n'y pas toucher |
| BizHawk de recherche (à Claude) | `C:\Users\me\archipelago\BizHawk-research\EmuHawk.exe`, **partagé avec IE1 et IE2**. Version 2.11.1, qui a un **cœur 3DS (*Encore*, dérivé de Citra)**. Cœur DS (melonDS) : stylet détaché de la souris, horloge fixée au 2010-01-01 (IE1 C36, C37, D29) : ne pas changer ces réglages, IE1 et IE2 en dépendent. Cœur 3DS (IE3 seulement, D16, C14) : par défaut, sauf stylet / inclinaison détachés de la souris et `UseRealTime` = false ; langue = `CFGSystemLanguage` de `config.ini` (1 anglais, 2 français), à changer **BizHawk fermé** (fermeture propre : `closewin.ps1 -ProcessId <pid>`, qui enregistre `config.ini`). Un état ne se charge qu'avec les réglages où il a été pris, sinon fenêtre bloquante. Sauvegarde du jeu 3DS : dossier `3DS\User` du cœur (à confirmer à la 1re sauvegarde en jeu). Ses SaveRAM et états portent le nom du jeu, donc les jeux ne se mélangent pas |
| PopTracker de Claude | `C:\Users\me\archipelago\PopTracker-research\poptracker.exe` (prêté à l'utilisateur : sauvegarder puis remettre sa config, skill `live-test`) |
| melonDS | `C:\Users\me\Downloads\melonDS.exe` : à l'utilisateur, **ne pas y toucher**, ni à ses sauvegardes |
| **ROM 3DS de l'utilisateur (le jeu du world)** | `D:\ROMs\Inazuma Eleven 3 - Team Ogre Attacks! (Europe) (En,Fr,De).3ds` (copie de sa cartouche, décryptée, SHA-1 `1622f3d8…6492`, C5) : **jamais dans Git**, **lecture seule** |
| ROM DS japonaises (référence seulement) | L'utilisateur a **supprimé ses originaux** (2026-12-12) : il ne reste que les copies de Claude dans `ie3_research\` (`ie3_spark.nds`, `ie3_bomber.nds`, `ie3_ogre.nds`). Ne pas lui en parler ni lui en demander : la cible est la 3DS |
| Dossier de recherche (Windows) | `C:\Users\me\archipelago\ie3_research\` (chemin WSL dans `research/scripts/paths.py` ; autre PC : variable `IE3_RESEARCH_DIR`). Contient la copie de Claude du jeu 3DS **`ie3_ogre_eu.3ds`** (la ROM de travail), celles des 3 ROM DS de référence (`ie3_spark.nds`, `ie3_bomber.nds`, `ie3_ogre.nds`), `remote.lua`, `trace.lua`, `trace_session.luases`, `restart_research.ps1`, `winshot.ps1`, et les dossiers `remote/` (ordres, captures), `dumps/` (photos de la mémoire), `states/` (états nommés) |
| Outils Python de recherche | `research/.venv` de ce dépôt (`python3 -m venv research/.venv && research/.venv/bin/pip install -r research/requirements.txt`), déjà créé |

BizHawk et son script Lua tournent sous **Windows**, comme le BizHawk Client : il ne parle au script que par
`localhost` côté Windows. Le code, les tests et la génération se font dans WSL.

**Lancer BizHawk pour la recherche** (par défaut le jeu 3DS `ie3_ogre_eu.3ds` ; `-Rom ie3_spark.nds` pour une ROM DS de référence ;
`-Lua C:\Users\me\archipelago\ie3_research\trace_session.luases` pour la télécommande + le traçage) :
```
powershell.exe -ExecutionPolicy Bypass -File C:\Users\me\archipelago\ie3_research\restart_research.ps1
```
Ce script ne ferme que les EmuHawk de recherche qui jouent une ROM d'`ie3_research` : celui d'IE1 ou d'IE2 (même
BizHawk, autres conversations) reste ouvert. Deux EmuHawk de recherche peuvent tourner ensemble, mais **un seul peut
parler au BizHawk Client** (port 43055) : avant un essai réel, vérifier qu'aucun autre essai ne tourne.

On le pilote ensuite avec `python3 research/scripts/remote.py "shot ecran" "read <offset hex> <octets>"`.
- Ordres : `press`, `wait`, `shot`, `dump`, `read`, `write`, `save`, `load`, `touch`, `swipe`, `analog`, `watch`,
  `buttons`, `domains`, `system`, `frame`, `speed`, `saveram`, `reboot` (détail en tête de `remote.lua`).
- **Jeu 3DS (C10–C15)** : domaine **`FCRAM`**, adresses = **offsets FCRAM** (`read 72DF008 8`) ; `dump <nom>` = 128
  Mio (16 s pour 256), ou `dump <nom> <début> <taille>`. Stylet : point de l'écran tactile = capture − (40, 240).
  **Pas de traçage** (pas de rappels mémoire) : `watch <adresse> <taille> <images>` note l'image de chaque
  changement, en même temps que les ordres suivants. `speed 400` ≈ 160 images/s.
- ROM DS de référence : `read` / `write` prennent un **offset « Main RAM »** (sans `02`) ; `trace.py` prend une
  **adresse DS** (avec `02`). `write` veut des octets séparés par des espaces.
- **Jamais deux `remote.py` en même temps** (même fichier d'ordres).
- Les `.lua`, `.ps1` de `research/scripts/` sont recopiés dans `ie3_research\` : BizHawk et PowerShell lisent ces
  copies. Après une modification, recopier.
- La ROM de travail des scripts Python se choisit avec `IE3_ROM=ogre3ds|spark|bomber|ogre` (`ogre3ds` par défaut,
  D10). Jeu 3DS : `rom3ds.Game` (fichiers de l'archive, par langue), `ctr.py`, `level5.py` (#4) ; `rom_find.py` ne lit
  que les ROM DS.
- Copies de Claude des deux autres versions 3DS (#11) : `ie3_bomb_eu.3ds` (*Bomb Blast*) et `ie3_bolt_eu.3ds`
  (*Lightning Bolt*, extraite du zip de l'utilisateur), dans `ie3_research\`.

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
1. **Lire la ROM d'abord** : la plupart des adresses mémoire d'IE1 et d'IE2 ont été trouvées dans le code avant
   tout essai. Pour IE3 3DS : RomFS, archive `archive_op.fa` (Level-5 `B123`), code ARM11 de `.code` et des modules
   `.cro` (capstone, mode ARM / Thumb). La ROM DS de The Ogre aide à comprendre (mêmes scripts SSD, mêmes tables
   d'origine : à vérifier dans l'archive 3DS).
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
  **français**. Noms anglais et français : **tirés de la ROM 3DS européenne** (noms officiels, D12), jamais
  inventés.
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
