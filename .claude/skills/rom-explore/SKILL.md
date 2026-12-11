---
name: rom-explore
description: Méthode pour lire la ROM d'Inazuma Eleven 3 (DS) sans émulateur : fichiers et tables (ndspy), scripts SSD (ssd.py), textes, code ARM9 et overlays (capstone, rom_find.py), comparaison Spark / Bomber / The Ogre, texte japonais. À utiliser avant toute recherche en mémoire, pour trouver un format de fichier, une table de noms, une commande de script ou la fonction qui écrit une valeur.
---

# Lire la ROM (Inazuma Eleven 3)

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

## 5. Comparer les versions
- Spark / Bomber : mêmes fichiers sauf vidéos et images de fin ; seul `INAZUMA.INI` diffère parmi les fichiers communs
  (C2). ARM9 de même taille : comparer octet par octet.
- The Ogre : autre jeu sur le même moteur (1 852 fichiers contre 3 805, 133 overlays contre 127, ARM9 plus court,
  cartes en paquet). Tout y est à revérifier à part.
- Une ROM traduite par des fans (si l'utilisateur en choisit une) : comparer ses fichiers et son ARM9 à l'originale.

## 6. Noter
- Constat (C) ou décision (D) dans `research/decisions.md`, avec la méthode (« lecture de la ROM, fichier X »).
- Un nom tiré de la ROM va dans `research/rom_names.md` **par le script d'extraction**, jamais à la main (IE1 D19).
- Un outil réutilisable va dans `research/scripts/`, avec un test dans `research/tests/` qui n'a pas besoin de la ROM.
