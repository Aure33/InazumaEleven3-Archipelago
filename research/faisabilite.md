# Étude de faisabilité : lieux, objets, objectif, versions, plateforme 3DS

Date : 2026-12-12 (issue #3). Jeu : *Team Ogre Attacks!* 3DS européen (`AXGP`, D10). Ce qui est marqué **ROM** a été
lu dans la copie de Claude (`rom3ds.py`, #4) ; **jeu** = vu dans le BizHawk de recherche (#18) ; ce qui vient de mes
souvenirs ou d'IE1 / IE2 est marqué **hypothèse**. But demandé : **les mêmes fonctions qu'IE1 et IE2**
([lecons_ie1_ie2.md](lecons_ie1_ie2.md) §8).

Contrainte, la même qu'IE1 / IE2 : **pas de patch de la ROM**. Le client lit et écrit la mémoire : il voit presque
tout, donne des objets facilement, mais **ne peut pas empêcher** le jeu de faire quelque chose ; il reprend ou efface
après coup.

## 1. Ce que la ROM contient (faits)

| Donnée | Nombre | Source |
|---|---|---|
| Objets nommés | 825 : 12 soins, **377 manuels**, 22 « manuels (?) » (catégorie 0x12, techniques de tir à deux ?), 99 maillots, 105 crampons, 69 gants, 22 bracelets, 11 pendentifs, 55 formations, 5 sortes de points (amitié, prestige, expérience), **16 objets clés** (7 clés de porte, 6 objets de quête, 3 jetons), **32 objets de l'histoire** (5 cartes de région, 13 tickets, 11 *Final Notebook*, 2 souvenirs, Canon’s communicator) | ROM, `item.dat` (C8, C9), [rom_names.md](rom_names.md) |
| Coffres | `treasurebox.dat` : 358 cases avec un objet ; **356 posés sur une carte** (tous avec un objet, aucun sur deux cartes), 2 cases jamais posées | ROM, `mrobj` (C17) |
| Contenu des coffres | 74 manuels + 11 de la catégorie 0x12, 46 crampons, 33 lots de points, 26 bracelets, 17 pendentifs, 17 formations, 7 gants, 50 soins, **57 jetons** (rouge / bleu / jaune), **13 objets de l'histoire** (Map of Nara / Osaka / Okinawa, Gemini / Epsilon / Royal Redux / Inazuma / Concert Ticket, Ticket from the Future, Final Notebook Vol. 1 / 6 / 8 / 9), 5 Old pin badges | ROM |
| Coffres par lieu | Japon : forêt du Fuji (`mr16`, 46), Inazuma (`mr01`–`mr08`, `mr19`, 68), Tokyo (`mr20`, 17), anciennes régions d'IE2 (Nara, Hokkaido, Kyoto, Ehime, Osaka, Fukuoka, Okinawa : 57) ; île de Liocott (`mr21`–`mr33`, 142) ; mont Magnito (`mr34`, 13) ; futur et manoir de Garshield (`mr88`, 11) ; stade des Ogres (`mr35`, 2) | ROM, `SCRIPTINFOMAP.TXT` |
| Histoire | **prologue** (futur, `eve3250…`/`3251…`, 13 scènes) + **chapitres 1 à 10** (66, 33, 20, 43, 60, 30, 21, 16, 28, 21 scènes) + un chapitre 11 d'une scène (après la fin ?) ; jalons « You completed chapter 3 … 10! » | ROM, `EVENTINFO.TXT`, `DEBUG_SCRIPT_LIST.txt`, `JinmyakuData.dat` |
| Matchs | `games.dat` : 1 024 fiches, 599 non vides ; 86 scripts de match | ROM (ordre de l'histoire : #8) |
| Matchs amicaux / compétitions | **10 parcours de compétition** (« Exhibition Route », « Mystery Competition Route », « Dave’s Ultimate Tournament »…) et 16 tournois propres à The Ogre (`TournamentName01–16`) ; `premiumcondition_hurri.dat` (Piston Berryz, Team Ogre… : équipes à débloquer ?) | ROM |
| Défis | conditions de victoire (« Win with a team composed entirely of Air element players! »…), `PracticeGame0–9F` | ROM, `ClearCondition.dat` |
| Recrutement | recrutement par recherche de joueurs (`usearch.dat`, `ScoutSpCode.dat`), réseau (`JinmyakuData.dat` : 2 recrues seulement), classeur `BinderData_O` / `sp_binder` | ROM (#16) |
| Boutiques | 55 listes (G-Mart, Kool Kit, Magic Moves… dans chaque camp de Liocott) | ROM |
| Dons de l'histoire | ~40 dons dans les scènes des chapitres (`0x404B` dans `eve32CC…`), sans compter les débuts de chapitre (maillots et gants redonnés) ; 438 dons dans `eve33…` (scènes annexes, à trier) | ROM, `ssd.py` |
| Joueurs | `unitbase.dat` : 2 582 fiches (104 octets) | ROM |

Régions (`SCRIPTINFOMAP.TXT`) : Japon au début (Raimon `mr19`, Tokyo `mr20` avec l'aéroport et le stade des
qualifications d'Asie, puis les régions d'IE2 visitables), **île de Liocott** pour le tournoi mondial (`mr21` aéroport et
port, `mr22`–`mr28` zones des pays, `mr29`–`mr33` îles des stades), mont Magnito (`mr34`, donjon), **futur**
(`mr88`, prologue de The Ogre), stade des Ogres (`mr35`), forêt du Fuji (`mr16`, 75 cartes, après-jeu ?), nouveau
centre d'entraînement (`mr17`).

## 2. Ce qui change par rapport à IE1 et IE2

1. **Plateforme 3DS** (#18, C10–C15) : le jeu tourne bien dans BizHawk, la mémoire se lit et s'écrit, les adresses sont
   stables (redémarrage, langue). Mais **pas de traçage** : le cœur Encore n'a pas de rappels mémoire. Or le traçage a
   trouvé l'erreur la plus coûteuse d'IE1 (C81, DeathLink). Remplacement : `watch` (image de chaque changement) + lecture
   du code ARM11 + essais à score serré. Plus lent, faisable.
2. **Les données sont celles du DS** (C9, D14) : scripts, coffres, tables ; outils d'IE2 repris tels quels. Le
   chapitre d'un coffre se date comme dans IE2 (graphe des cartes + scènes, #5, #7).
3. **Deux grandes zones** : le Japon, puis l'île de Liocott. **Question n° 1 en jeu** : peut-on revenir au Japon une
   fois à Liocott (hypothèse : oui, par la caravane ou l'avion, au moins après la fin) ? Sinon ses coffres seraient
   manqués pour toujours, ce qu'un randomizer ne doit jamais permettre.
4. **Plus d'objets de l'histoire** : 5 cartes de région (*Map of Nara*…), 13 tickets, 11 *Final Notebook*. Hypothèses
   à vérifier (#6) : les cartes de région ouvrent la région dans la caravane, les tickets débloquent des équipes ou
   des parcours de compétition, les *Final Notebook* donnent des techniques. Si c'est vrai, ce sont de **vrais objets de
   progression** : c'est ce qui manquait à IE1 et IE2 (peu de clés).
5. **Jetons** (57 coffres) : probablement la monnaie de la machine à capsules (`CapsulePoint.dat`). Filler.
6. **Trois versions sur un seul code** (C16) : voir § 6.

## 3. Lieux possibles

| Idée | Nombre | Faisabilité | Avis |
|---|---|---|---|
| **Coffres** | 356 (à dater, #5) | Haute : méthode d'IE1 (bit du coffre, reprise de l'objet d'origine) | **Oui, v1** ; ceux de l'après-jeu (forêt du Fuji, mont Magnito ?) avec une option, comme IE1 |
| **Matchs de l'histoire** gagnés | ~20–30 (à compter, #8) | Haute (étape de l'histoire) | **Oui, v1** |
| **Fins de chapitre** | 10 (+ prologue) | Haute | **Oui, v1** |
| **Dons de l'histoire** | ~40 (à trier) | Haute | **Oui, v1** |
| **Boutiques** (`shop_checks`) | 0–8 articles par boutique à comptoir | Moyenne (IE1 / IE2 l'ont fait) | Option, M7 |
| **Matchs amicaux / parcours de compétition** (`friendly_matches`, notes) | 10 parcours + 16 tournois | Moyenne | Option, M7 |
| **Défis** (`challenge_wins`) | paliers | Moyenne (compteurs à trouver) | Option, M7 |
| **Recrues** (`recruits`, `special_recruits`) | paliers / liste | Moyenne | Option, M7 |

Total v1 (lignes « Oui ») : **environ 430 lieux** si tous les coffres sont dans l'histoire. C'est beaucoup plus qu'IE1
(~215) ; si une partie est d'après-jeu, elle passe derrière une option.

## 4. Objets possibles

| Idée | Faisabilité | Avis |
|---|---|---|
| Soins, points (amitié, prestige), jetons | Haute (écrire la quantité, IE1 C44) | **Filler** |
| Équipement, manuels, formations | Haute | **Utile** |
| **Clés de porte** (Club room, Gym, Sweet shop, Laboratory, Canon’s house, Tunnel, Key of Legends) | à vérifier (#6) : le jeu les vérifie-t-il dans le sac, sans les consommer (IE1 C27) ? | **Progression** si oui |
| **Cartes de région, tickets, Final Notebook** | à vérifier (#6), voir § 2 | **Progression** si elles ouvrent un accès |
| Objets de quête (Old pin badge, Healing herb, Shadow lizard…) | à vérifier (#6) | Laissés à l'histoire, sauf s'ils ouvrent un accès |
| `progressive_chapters` (objet « Progressive Chapter » qui retient l'histoire, IE1 D55) | Moyenne : écrire l'étape « calme − 1 » hors scène ; il faut la valeur « scène en cours », sans traçage | **Oui**, activé par défaut comme IE1 / IE2 |
| Techniques de l'histoire bloquées (`story_techniques`) | Moyenne (IE1, expérimental) | Option |

## 5. Objectif

| Option | Pour | Contre |
|---|---|---|
| **Fin de l'histoire** (finale du tournoi mondial, puis le match contre **Team Ogre** propre à cette version : hypothèse, à confirmer au #8) | Clair | — |
| Fin d'un chapitre au choix (`goal: chapter`, `goal_chapter`) | Parties courtes | — |
| Après-jeu (forêt du Fuji, parcours de compétition, équipes à tickets) | Long | Recherche en plus |

Recommandation : **fin de l'histoire** par défaut, et `chapter` dès la v1 (comme IE1 / IE2).

## 6. Les trois versions 3DS

Les trois cartouches européennes sont copiées (`ie3_ogre_eu.3ds`, `ie3_bomb_eu.3ds`, `ie3_bolt_eu.3ds`). ROM (C16) :

| | Team Ogre Attacks! | Bomb Blast | Lightning Bolt |
|---|---|---|---|
| Code | `CTR-P-AXGP` | `CTR-P-AXBP` | `CTR-P-AXSP` |
| Archive | `archive_op.fa` | `archive_bp.fa` | `archive_sp.fa` |
| Module du jeu `ina_main3ogre.cro` | identique dans les trois, octet pour octet | | |
| `.code` | 6 octets diffèrent : la version (5 / 4 / 3) et la lettre de l'archive (`o` / `b` / `s`) | | |

Chaque archive contient les données des trois jeux (`inazuma3/`, `inazuma3_ogre/`, C7). **Conséquence probable** : mêmes
adresses mémoire dans les trois (à vérifier en jeu, #11), et un seul world. Comme IE2 (D21 d'IE2) : **pas d'option de
version** ; un lieu propre à une version porte les noms des versions. La v1 se fait sur *Team Ogre Attacks!* ;
*Bomb Blast* et *Lightning Bolt* suivent quand les adresses sont vérifiées (#11), si l'utilisateur le veut.
Différence connue entre les jeux : The Ogre a le prologue du futur et Team Ogre ; Spark / Bomber ont leurs paires
`B` / `F` (C2, comme Firestorm / Blizzard).

## 7. Langues

Anglais d'abord (D12) : noms du world et du pack tirés de `rom_names.md`. Le français se choisit par la langue de la
console (C14) et **ne change pas les adresses** (C12) : un seul client pour les deux. Le joueur règle la langue dans
BizHawk (3DS > Settings) : à écrire dans `setup_fr.md`.

## 8. Les fonctions d'IE1 / IE2 (§ 8 des leçons) dans IE3

| Fonction | IE3 | Remarque |
|---|---|---|
| Lieux : coffres, matchs, fins de chapitre, dons | ✓ v1 | dater chaque coffre (#5, #7) |
| Objets de progression | ✓ v1 | clés, cartes de région, tickets : à vérifier (#6) |
| `goal` + `goal_chapter` | ✓ v1 | |
| `progressive_chapters` | ✓ v1 | « scène en cours » à trouver sans traçage |
| `friendly_matches`, `friendly_match_grades` | M7 | parcours de compétition, tournois |
| `challenge_wins` | M7 | |
| `recruits`, `special_recruits` | M7 | |
| `shop_checks` | M7 | 55 listes |
| `exp_multiplier` | M7 | une instruction ARM11 du module, revérifiée à chaque passage (IE1 D58) ; le module ne bouge pas (C12) |
| `story_techniques` | M7, expérimental | |
| `death_link` + `death_link_penalty` | M7 | Game Over dans IE3 ? « en match » / « match fini » à valider **sans traçage** (watch + code + scores serrés) |
| Coffres et boutiques qui annoncent l'objet Archipelago | M7 | réécrire le texte « You got %s! » en mémoire (IE1 C79) : à retrouver dans les textes chargés |
| Compteur des objets reçus dans la sauvegarde | ✓ v1 | octets libres sauvegardés à trouver (IE1 C46) |
| Fichier `.apie3` | M4 | voir risque n° 4 |
| Pack PopTracker (mini-cartes `minimap_mrXXyYY_mn.arc`) | M6 | format des `.arc` (`ARCV`) à lire |
| Outils (`mass_seeds.py`, `live_test.sh`, `friend.py`, `check_poptracker.py`), CI, docs | ✓ | repris d'IE2 |

## 9. Risques

1. **Pas de traçage** (C11) : toute valeur d'état (match, scène) se valide par `watch`, le code ARM11 et des cas serrés.
   Plus de temps par adresse qu'IE1 / IE2.
2. **Machine des joueurs** : le cœur 3DS demande OpenGL 4.3 et plus de puissance que le DS. À vérifier sur le PC de
   l'utilisateur et du testeur (BizHawk 2.10 ou plus récent).
3. **États liés aux réglages** (C14) : un état pris dans une autre langue est refusé par une fenêtre bloquante. Pour les
   joueurs, sans effet (ils jouent sur leur sauvegarde).
4. **`.apie3` et la ROM de 2 Gio** : IE1 copiait la ROM ; ici la copie est longue. Préférer ouvrir la ROM du joueur là
   où elle est, et la reconnaître par l'en-tête (code `CTR-P-AXGP`) plutôt que par une empreinte de 2 Gio. À décider
   au M4.
5. **Retour au Japon** (§ 2, n° 3) : si impossible, les coffres du Japon doivent être pris avant le départ (logique)
   ou exclus.
6. **Taille** : 356 coffres et ~600 matchs ; dater chaque coffre est le gros du travail du M1 (#5, #7).

## 10. Proposition pour la v1 (à valider)

- **Lieux** : coffres de l'histoire, matchs de l'histoire gagnés, fins de chapitre, dons de l'histoire. Coffres
  d'après-jeu derrière une option.
- **Objets** : objets d'origine de ces lieux ; soins, points, jetons en filler ; équipement, manuels, formations en
  utile ; clés, cartes de région, tickets en progression **s'ils ouvrent vraiment un accès** (#6).
- **Objectif** : fin de l'histoire (Team Ogre), ou fin d'un chapitre au choix ; `progressive_chapters` activé par
  défaut.
- **Version** : *Team Ogre Attacks!* d'abord ; un world sans option de version, prêt pour *Bomb Blast* / *Lightning
  Bolt* (#11).
- **Langues** : noms anglais ; client identique en français.
- **Options du M7** : les mêmes qu'IE1 / IE2 (§ 8), mêmes noms.

## 11. Recherches à faire ensuite

Dans la ROM (M1) : #5 dater chaque coffre ; #6 clés, cartes de région, tickets, *Final Notebook* (qui les vérifie ?) ;
#7 graphe des cartes et retour au Japon ; #8 ordre des matchs et fin de l'histoire.
En jeu (M2) : #9 jouer l'histoire avec des états nommés ; #10 inventaire, bit des coffres, étape de l'histoire, scène en
cours, octets libres sauvegardés, carte en cours (C13) ; #11 mêmes adresses dans *Bomb Blast* et *Lightning Bolt*.
