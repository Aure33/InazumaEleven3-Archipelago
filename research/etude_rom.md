# Inazuma Eleven 3 : premier regard sur les ROM

## Le jeu 3DS européen (la cible du world, D10)

Date : 2026-12-12. Lu en Python simple (en-têtes NCSD / NCCH, RomFS), rien vu en jeu.

| Version | Fichier de l'utilisateur (`D:\ROM _3ds\`) | Copie de Claude (`ie3_research\`) | Code | SHA-1 |
|---|---|---|---|---|
| Team Ogre Attacks! (FR : Les Ogres attaquent !) | `Inazuma Eleven 3 - Team Ogre Attacks! (Europe) (En,Fr,De).3ds` | `ie3_ogre_eu.3ds` | **`CTR-P-AXGP`**, Title ID `00040000000F7F00` | `1622f3d8143b5e719089c641b67c441a3bca6492` |

- Image NCSD de 2 Gio (non réduite), **décryptée** (C5). Langues : anglais, français, allemand.
- RomFS (C6) : 1 723 fichiers ; `archive_op.fa` (1,01 Go, signature `B123`) contient l'essentiel des données ;
  dossiers `en/`, `fr/`, `de/` (sons et voix) ; code dans `.code` et `cro/ina_main3ogre.cro`, `cro/ina_menu.cro`.
- Les autres versions européennes (*Lightning Bolt* = Spark, *Bomb Blast* = Bomber) ne sont pas copiées.

### Lire les fichiers (#4, C7–C9)
- `research/scripts/ctr.py` : image NCSD → NCCH → ExeFS (`.code` décompressé) et RomFS (`ctr.py info`, `ls`, `exefs`).
- `research/scripts/level5.py` : archive `B123` (`archive_op.fa`) et fiches brouillées (`unscramble`).
- `research/scripts/rom3ds.py` : `Game().get("logic/item.dat", "en")`, `Game().pack("eve", "en")` ; en ligne de commande
  `rom3ds.py ls [préfixe]`, `find "<texte>"`, `extract <chemin> <fichier>` (hors du dépôt).
- `research/scripts/extract_rom_data.py` → `research/rom_names.md` (objets, coffres, boutiques, techniques, équipes,
  débuts de chapitre ; anglais et français).

| Où | Quoi |
|---|---|
| `en/`, `fr/`, `de/inazuma3_ogre/data_iz/logic/` | tables par langue : `item.dat` (brouillé), `item.STR`, `command.dat` / `.STR`, `team.pkh` / `.pkb`, `unitbase.dat` / `.STR`, `ShopName.dat`, `shop.dat`, `JinmyakuData.dat`, `TournamentName01–16.dat`… |
| `en/`, `fr/`, `de/inazuma3_ogre/data_iz/script/` | scripts SSD par langue : `eve`, `evet`, `mch`, `mcht`, `blogpost.dat` |
| `inazuma3_ogre/data_iz/script/` | commun : `mr` / `mrobj` (cartes, même paquet que le DS), `act`, `help`, `treasurebox.dat`, `dgntreasure.dat`, `dgnmatch.dat`, `rpgencountf.dat` |
| `inazuma3_ogre/data_iz/` | fichiers de développement : `EVENTINFO.TXT`, `SCRIPTINFO.TXT`, `SCRIPTINFOMAP.TXT`, `DEBUG_SCRIPT_LIST.txt`, `DEBUG_MAPJUMP_LIST.TXT`, `INAZUMA.INI` ; `logic/games.dat` / `.STR` (matchs) |
| `inazuma3/`, `<lang>/inazuma3/` | données de Spark / Bomber (*Lightning Bolt* / *Bomb Blast*) aussi présentes sur cette cartouche |
| `cro/ina_main3ogre.cro` | code principal du jeu (module CRO) ; fonction de déchiffrement des fiches à 0x18B138 (C8) |

Reste à comprendre : la forme de `mr.pkh` (cartes, même fichier que sur DS, #5 / #7), `games.dat` (matchs, #8).

## Les ROM DS japonaises (référence seulement, D11)

Date : 2026-12-11. Lu avec `ndspy` dans les ROM de l'utilisateur (`D:\Rom DS\`, lecture seule) et les outils repris
d'IE2 ; rien n'est encore vérifié en jeu. Fait par la conversation d'IE1, à la création du projet.

## Les 3 ROM (C1)

| Version | Fichier de l'utilisateur (`D:\Rom DS\`) | Copie de Claude (`ie3_research\`) | Code | Rév. | SHA-1 | MD5 |
|---|---|---|---|---|---|---|
| Spark | `Inazuma Eleven 3 - Sekai e no Chousen!! - Spark (Japan).nds` | `ie3_spark.nds` | **`BE8J`** | 0 | `b19ccf3d9621af390f677da4af8be0fc5b29d609` | `0a68100507070cdfdd8258e780ba412f` |
| Bomber | `Inazuma Eleven 3 - Sekai e no Chousen!! - Bomber (Japan).nds` | `ie3_bomber.nds` | **`BEZJ`** | 0 | `3360a00373742f5611161e13c05579b11ebc0f07` | `97e17cce95c6d26157c642ffc46e401f` |
| The Ogre | `Inazuma Eleven 3 - Sekai e no Chousen!! - The Ogre (Japan).nds` | `ie3_ogre.nds` | **`BOEJ`** | 0 | `9380f1d7ee75e7c6ef24f1b76c88ecdc85088957` | `de2690e8035a695bb65334599affeb7c` |

En-tête commun : titre interne `INAZUMA11` (le même qu'IE1 et IE2), taille 512 Mo. **Les trois sont japonaises** : il
n'y a jamais eu de version européenne d'IE3 sur DS (l'Europe a eu IE3 sur 3DS). `ROM_TIME.TXT` vaut `10/02/08 12:41`
dans les trois (même pour The Ogre, sortie plus tard : à ne pas prendre pour une vraie date).

| | Spark | Bomber | The Ogre |
|---|---|---|---|
| Fichiers | 3 805 | 3 805 | 1 852 |
| ARM9 décompressé | 627 768 | 627 768 | 620 216 |
| Overlays ARM9 | 127 | 127 | 133 |
| `IZ_TYPE` (`INAZUMA.INI`) | 0 | 1 | 0 |
| Scripts de carte | 331 `mrXXyYY.mbld` / `.mdjd` séparés | idem | un paquet `mr.pkb` / `mrobj.pkb` |
| Scripts d'événements (`script/eve.pkb`) | 3 356 | même fichier que Spark | 3 618 |

## Spark et Bomber : presque le même jeu (C2)

Mêmes 3 805 noms de fichiers, sauf les vidéos (`op00b/f`, `pv_b/f`) et les images de fin (`pic2d/ending/eddbNN` /
`eddfNN`). Parmi les fichiers communs, **seul `INAZUMA.INI` diffère** (`IZ_TYPE`). Les données propres à chaque version
sont en paires suffixées `B` / `F` dans les deux ROM (`PracticeDataB/F.dat`, `PracticeGame0–8B/F.dat`,
`BinderData_B/F.dat`…), comme Firestorm / Blizzard d'IE2. Code : ARM7 identique, ARM9 de même taille avec 2 041 octets
différents, un seul overlay différent (le n° 15).

## The Ogre : un autre jeu sur le même moteur (C2)

`IZ_TYPE=0` (côté Spark), seulement les fichiers `F`, plus ses propres fichiers : `BinderData_O.dat`,
`BinderData_AREA.dat`, `PracticeGame9F.dat`, `TournamentItem01–07.dat`, `bfmt/ver0011–0035.bin`… Moitié moins de
fichiers car les cartes sont en paquet (`script/mr.pkb`, `mrobj.pkb`). `read_raw_pack` lit 300 entrées de `mr.pkh`, mais
leurs numéros n'ont pas la forme attendue : **format à comprendre** (IE2 lit `mr_mbld.pkb`). ARM7 identique aux deux
autres, ARM9 plus court, 6 overlays de plus. `EVENTINFO.TXT` a un 12e début : `eve31120000` « プロローグ » (prologue).

## Le texte est japonais (C3)

Pas de dossier de langue : `data_iz/logic/item.STR`, `script/eve.pkb` directement. Texte en Shift-JIS, avec des
furigana sous la forme `[漢字/かな]` (« とれたてのおいしい[水/みず]。 », début de `item.STR`). `rom_text.decode` lit le
japonais par défaut et `rom_text.plain` retire les furigana.

## Les outils d'IE1 / IE2 marchent (C4)

`ssd.py` lit `script/eve.pkb` : **3 356 scripts (Spark), 3 618 (The Ogre), 0 échec**. Commandes connues présentes
(Spark / The Ogre) : `0x4037` 2 076 / 2 276, `0x4020` 850 / 894, `0x404B` 735 / 782, `0x2014` 1 356 / 1 494, `0x4021`
17 / 20. Débuts de chapitre `eve31010000` … `eve31110000` (IE1 : 91…, IE2 : 21…). `treasurebox.dat` fait 16 400
octets dans les trois ROM, comme IE2 (1 025 cases de 16 octets : à vérifier). `item.dat` : 45 056 octets. **`evet.pkb` (textes des événements) n'est pas compressé en LZ10**, contrairement à IE2 :
`rom_find.pack` essaie le LZ10 puis lit en brut.

Fichiers de développement présents, comme dans IE1 et IE2 : `DEBUG_SCRIPT_LIST.txt`, `DEBUG_MAPJUMP_LIST.TXT`,
`EVENTINFO.TXT`, `SCRIPTINFO.TXT`, `SCRIPTINFOMAP.TXT`, `MCSFILE.TXT`, `DEBUG_BGM_LIST.txt`, `INAZUMA.INI`
(`RPG_SCRIPT_NO=31010000`).

## Traductions de fans (à vérifier, sources peu fiables)

Recherche web du 2026-12-11 : une traduction anglaise de The Ogre existerait (patch daté 2025-08-17, après une
ancienne traduction partielle abandonnée de 2013) ; rien de fiable pour Spark / Bomber ni pour le français. À
confirmer avec l'utilisateur (issue « langue »), sans copier de données d'un patch sans licence.

## Suite

Issues du jalon M1 : choix de la langue et de la ROM principale (avec l'utilisateur), étude de faisabilité, script
d'extraction des noms.
