---
name: ram-diff
description: Procédure pour trouver ou confirmer une adresse mémoire d'Inazuma Eleven 3 (jeu 3DS européen Team Ogre Attacks!, cœur Encore) dans BizHawk, pilotée par la télécommande (photos avant / après, traçage des accès, écriture sur les états de Claude) et notée dans research/ram_map.md. À utiliser dès qu'on cherche où le jeu range une valeur (coffre ouvert, objet, argent, étape d'histoire, position, état du jeu).
---

# Trouver une adresse mémoire (Inazuma Eleven 3)

> **Jeu 3DS (D10–D13).** Le world vise *Team Ogre Attacks!* 3DS européen (`ie3_research\ie3_ogre_eu.3ds`, cœur
> *Encore* de BizHawk). Ce qui suit vient d'IE1 / IE2 (DS) : les étapes restent bonnes, mais les noms de domaine
> mémoire, les adresses `0x02…`, le stylet et les outils DS sont **à adapter à la 3DS** (#18). Les ROM DS japonaises
> ne servent que de référence.

Tout se fait :
- sur la copie de recherche du jeu 3DS (`ie3_research\ie3_ogre_eu.3ds`) ;
- dans le **BizHawk de recherche** ;
- sur les **états de Claude** (emplacements 7, 8, 9 et états nommés).

Jamais sur les sauvegardes de l'utilisateur, et seulement quand il ne joue pas.

## 0. Préparer
1. Écrire la cible en une phrase : « l'octet qui passe de X à Y quand j'ouvre le coffre n° N ».
2. **Chercher d'abord dans la ROM** (skill `rom-explore`) : beaucoup d'adresses se lisent dans le code. Repartir de
   la fonction équivalente d'IE1 / IE2 (`research/lecons_ie1_ie2.md` §2), retrouvée par une constante ou un texte. Une adresse
   lue dans le code reste une **hypothèse** tant qu'elle n'est pas vue en jeu.
3. Vérifier que l'utilisateur ne joue pas et qu'aucun de ses BizHawk / BizHawk Client n'est ouvert :
   `powershell.exe -NoProfile -Command "Get-CimInstance Win32_Process | Where-Object { $_.Name -match 'EmuHawk|Archipelago' } | Select ProcessId,CommandLine"`.
4. Lancer BizHawk avec la télécommande (et le traçage si besoin, session `trace_session.luases`) :
   `EmuHawk.exe --lua=C:\Users\aurej\archipelago\ie3_research\remote.lua C:\Users\aurej\archipelago\ie3_research\ie3_ogre_eu.3ds`
5. Se placer juste avant l'action et sauver dans un emplacement de Claude : `remote.py "save 9"`.

## 1. Photos avant / après
1. `remote.py "dump avant"`, faire **une seule** action (`press`, `touch`…), puis `remote.py "dump apres"`.
2. Prendre deux photos sans rien faire, pour le bruit : `"dump bruit1" "wait 60" "dump bruit2"`.
3. Comparer les photos (dans `ie3_research\dumps`, `D=/mnt/c/Users/aurej/archipelago/ie3_research/dumps`) :
   - drapeaux : `python3 research/scripts/ram_diff.py flags $D/avant.bin $D/apres.bin $D/bruit2.bin` ;
   - octets : `python3 research/scripts/ram_diff.py diff $D/avant.bin $D/apres.bin --noise $D/bruit1.bin $D/bruit2.bin` ;
   - valeur suivie : `python3 research/scripts/ram_diff.py value 0x0CAD51 1 $D/*.bin`.
4. Recharger (`"load 9"`), refaire l'action, et recommencer jusqu'à moins d'une dizaine de candidats.

## 2. Traçage (qui écrit, qui lit)
1. `python3 research/scripts/trace.py on "W 020CAD51"` (adresse **DS**, avec `02`), puis faire l'action.
2. `python3 research/scripts/trace.py show` : `pc` = instruction qui accède, `lr` = d'où elle a été appelée. Relier
   ces adresses au code désassemblé (`rom_find.py arm`).
3. `python3 research/scripts/trace.py off`.

## 3. Valider
1. Écrire sur l'état de Claude (`remote.py "write 0CAD51 05"`), puis regarder l'effet : menu, porte, coffre.
2. Persistance : sauvegarder **en jeu**, redémarrer (`reboot`), recharger. Même adresse, même valeur ?
3. Pour un drapeau, noter l'octet **et** le bit (bit 0 = 0x01, bit 7 = 0x80).
4. **Langues et lancements** : vérifier que l'adresse est la même en anglais et en français (choix de langue de la
   console / du jeu) et après un redémarrage complet de l'émulateur (modules `.cro` chargés à l'exécution, C6).

## 4. Noter (obligatoire)
Dans `research/ram_map.md`, pour chaque élément : offset Main RAM, adresse DS, taille, sens, adresse dans chaque version,
statut, comment trouvé, date. Le statut ✅ demande au moins 2 essais concordants en jeu, dont un après rechargement de
la partie. Ajouter le constat (C) dans `research/decisions.md`.

## Pièges connus (IE1, IE2 sur DS : à revérifier sur 3DS)
- Les ordres `read` / `write` prennent un **offset « Main RAM »** (sans `02` : `0CAD51`) ; `trace.py` prend une
  **adresse DS** (`020CAD51`). Adresse DS = 0x02000000 + offset.
- Une téléportation (écrire la position) ne déclenche ni zone ni sortie : il faut **entrer à pied, depuis
  l'extérieur**.
- « Sortez votre stylet ! » : `swipe 60 170 200 40 15`. Clavier du nom : A et Start suffisent.
- Un état pris au tout début d'un chapitre force Mark vers l'objectif : prendre l'état un peu plus loin.
