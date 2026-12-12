---
name: rom-explore
description: Méthode pour lire la ROM d'Inazuma Eleven 3 sans émulateur : jeu 3DS européen (RomFS, archive Level-5 B123, code ARM11 et modules CRO) et ROM DS japonaises de référence (ndspy), scripts SSD (ssd.py), textes, code ARM9 et overlays (capstone, rom_find.py), comparaison Spark / Bomber / The Ogre, texte japonais. À utiliser avant toute recherche en mémoire, pour trouver un format de fichier, une table de noms, une commande de script ou la fonction qui écrit une valeur.
---

# Lire la ROM (Inazuma Eleven 3)

## 0. Le jeu 3DS (la cible, D10)
- Fichier : `/mnt/c/Users/aurej/archipelago/ie3_research/ie3_ogre_eu.3ds` (`paths.ROMS["ogre3ds"]`), jamais
  `D:\ROM _3ds`. Image NCSD décryptée ; partition 0 = NCCH `CTR-P-AXGP` à 0x4000 (C5).
- **Lire un fichier** (C7, D14) :
  ```python
  from rom3ds import Game
  game = Game()
  item = game.get("logic/item.dat", "en")      # en/inazuma3_ogre/data_iz/logic/item.dat
  chests = game.get("script/treasurebox.dat")  # inazuma3_ogre/data_iz/script/… (commun aux langues)
  eve = game.pack("eve", "en")                 # n° de script → SSD (ssd.parse)
  ```
  En ligne de commande : `rom3ds.py ls [préfixe]`, `rom3ds.py find "<texte>"`, `ctr.py info` / `ls` / `exefs`.
- **Mêmes fichiers et formats que le DS** (C9) : `treasurebox.dat` et `mr.pkh` identiques à la ROM DS de The Ogre ;
  `ssd.py` et les lecteurs d'IE2 marchent. Fiches d'`item.dat` brouillées : `level5.unscramble(fiche de 44 octets)`
  (C8). Texte : `rom_text.decode(…, accents=True)` (majuscules accentuées 0xD0–0xDF).
- Noms : `research/rom_names.md` (généré par `extract_rom_data.py`, jamais à la main).
- Code : `Game().cart.code()` = `.code` décompressé, chargé à 0x00100000 (`.text`), 0x0025F000 (`.rodata`),
  0x002A9000 (`.data`) ; modules `cro/ina_main3ogre.cro` (le jeu) et `cro/ina_menu.cro`, chargés à l'exécution
  (adresse en mémoire à lire en jeu, #18). Désassembler en ARM (et Thumb au besoin) avec capstone. Chercher une
  fonction par une instruction ou une constante (ex. `eor …, #0xAD`, C8), puis ses appelants (`bl`).
- Les sections suivantes décrivent les **ROM DS japonaises**, utiles comme référence (D11).

Toujours sur les **copies de Claude** (`/mnt/c/Users/aurej/archipelago/ie3_research/ie3_*.nds`), jamais sur
`D:\Rom DS`. Python : `research/.venv/bin/python`. ROM de travail : `IE3_ROM=spark|bomber|ogre`
(`research/scripts/paths.py`). Rien de la ROM ne va dans Git : seulement des noms, des nombres et des constats, avec
leur source.

## 1. Partir d'IE1 et d'IE2
IE1 et IE2 ont le même moteur. Avant de chercher, regarder ce qu'ils ont trouvé pour la même chose :
- `research/lecons_ie1_ie2.md` (résumé) ;
- puis leurs journaux (`~/Coding/ArchipelagoRom/InazumaEleven-Archipelago/research/decisions.md`,
  `~/Coding/ArchipelagoRom/InazumaEleven2-Archipelago/research/decisions.md`) ;
- et leurs scripts (`research/scripts/extract_rom_data.py`, `map_boxes.py`, `minimap.py`, `story_steps.py`,
  `build_world_data.py`) : **IE2 est le plus proche** (cartes en paquet `mr_mbld.pkb` / `mrobj.pkb`, comme The Ogre avec `mr.pkb` / `mrobj.pkb`).
Reprendre leur méthode, et revérifier chaque format sur IE3.

## 2. Fichiers et tables
```python
import ndspy.rom
from paths import ROM
rom = ndspy.rom.NintendoDSRom(ROM.read_bytes())
data = rom.getFileByName("data_iz/logic/item.dat")  # pas de dossier de langue dans les ROM japonaises
```
- `ndspy.lz10.decompress` pour les `.pac_` et les entrées de paquet compressées. Les paquets `.pkh` / `.pkb` se lisent
  avec `ssd.read_pack`, qui suppose du LZ10 : les paquets de cartes (`mr.pkb`, `mrobj.pkb` de The Ogre) ne le sont
  sans doute pas, à lire en brut (`read_raw_pack`). Spark et Bomber ont des `mrXXyYY.mbld` / `.mdjd` séparés, comme IE1.
- Pas de dossier de langue. Paires propres à chaque version : suffixes `B` / `F` (`PracticeDataB.dat`…), choisies
  par `IZ_TYPE` de `INAZUMA.INI` (Bomber = 1, Spark = 0) ; The Ogre a `IZ_TYPE=0`, seulement les fichiers `F` et ses
  propres fichiers (`_O`, `TournamentItem*`, C2).
- Texte : Shift-JIS, furigana « [漢字/かな] » (`rom_text.decode`, `rom_text.plain`).
- Une table : chercher sa taille de fiche (taille du fichier / nombre attendu), puis recouper un champ avec un nom
  connu.

## 3. Scripts SSD
- `ssd.parse(données)` : instructions (opcode, arguments typés, textes).
- `eve.pkb` : événements, n° = clé du paquet ; `evet.pkb` : leurs textes.
- Débuts de chapitre `31010000` … `31110000` (`EVENTINFO.TXT`) ; The Ogre a aussi `31120000` (prologue).
- Commandes connues d'IE1 : tableau du §1 de `lecons_ie1_ie2.md`. Chercher qui utilise une commande :
  `rom_find.py opcode 4037`. Une commande inconnue : son cas dans l'aiguillage des `0x40xx`, cas = opcode − 0x4001.

## 4. Code ARM
- ARM9 décompressé : `ndspy.code.MainCodeFile(rom.arm9, 0x02000000, rom.arm9PostData).save(compress=False)`.
- Overlays : `rom.loadArm9Overlays()` (adresse de chargement `.ramAddress`).
- `rom_find.py arm <adresse> <n> [overlay]` désassemble ; `rom_find.py callers <adresse>` donne les BL vers une
  fonction et les mots égaux à l'adresse ; `rom_find.py text "<texte>"` trouve un texte dans les fichiers.
- Pour trouver où une valeur est rangée en mémoire : trouver la fonction qui la manipule par une constante (n°
  d'objet, n° de script, texte affiché), puis lire l'adresse de base qu'elle charge (`ldr rX, =0x020…`).
- Bornes de la BSS : paramètres du module ARM9, à côté de la signature `0xDEC00621 0x2106C0DE` (IE1 C51). Comparer
  ces bornes entre versions donne le décalage des adresses.

## 5. Comparer les versions (DS)
- Spark / Bomber : mêmes fichiers sauf vidéos et images de fin ; seul `INAZUMA.INI` diffère parmi les fichiers communs
  (C2). ARM9 de même taille : comparer octet par octet.
- The Ogre : autre jeu sur le même moteur (1 852 fichiers contre 3 805, 133 overlays contre 127, ARM9 plus court,
  cartes en paquet). Tout y est à revérifier à part.
- La 3DS face au DS : chercher dans `archive_op.fa` les fichiers qui existent sur DS et comparer leur contenu.

## 6. Noter
- Constat (C) ou décision (D) dans `research/decisions.md`, avec la méthode (« lecture de la ROM, fichier X »).
- Un nom tiré de la ROM va dans `research/rom_names.md` **par le script d'extraction**, jamais à la main (IE1 D19).
- Un outil réutilisable va dans `research/scripts/`, avec un test dans `research/tests/` qui n'a pas besoin de la ROM.
