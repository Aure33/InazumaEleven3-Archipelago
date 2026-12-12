---
name: live-test
description: Procédure d'essai réel d'Inazuma Eleven 3 avec Archipelago (serveur dans WSL, BizHawk Client et BizHawk de recherche sous Windows, ROM de Claude), avec les vérifications de sécurité pour ne jamais gêner la partie de l'utilisateur. À utiliser pour vérifier le client, un objet reçu, un lieu envoyé, le DeathLink, le fichier .apie3 ou le pack PopTracker.
---

# Essai réel (Inazuma Eleven 3)

> **Jeu 3DS (D10–D13).** Le world vise *Team Ogre Attacks!* 3DS européen (`ie3_research\ie3_ogre_eu.3ds`, cœur
> *Encore* de BizHawk). Ce qui suit vient d'IE1 / IE2 (DS) : les étapes restent bonnes, mais les noms de domaine
> mémoire, les adresses `0x02…`, le stylet et les outils DS sont **à adapter à la 3DS** (#18). Les ROM DS japonaises
> ne servent que de référence.

Les modèles sont IE1 et IE2 : `tools/live_test.sh`, `tools/friend.py`, `tools/mass_seeds.py`,
`tools/check_poptracker.py` des dépôts `~/Coding/ArchipelagoRom/InazumaEleven-Archipelago` et
`~/Coding/ArchipelagoRom/InazumaEleven2-Archipelago`. Ils sont à reprendre ici au jalon M3/M4 ; adapter les noms
(`inazuma_eleven_3`, `ie3_research`).

## 0. Sécurité (à chaque fois)
1. **L'utilisateur ne joue pas** : sinon, lui demander avant.
2. **Aucun programme de l'utilisateur ne doit pouvoir se brancher sur l'essai** :
   `powershell.exe -NoProfile -Command "Get-CimInstance Win32_Process | Where-Object { $_.Name -match 'EmuHawk|Archipelago|poptracker' } | Select ProcessId,CommandLine"`.
   - Un `C:\ProgramData\Archipelago\…` (son Launcher ou son BizHawk Client) ouvert : **ne pas lancer**. Son client se
     brancherait sur le BizHawk de Claude (port 43055) et se déconnecterait de sa room (arrivé sur IE1 le
     2026-12-04). Lui demander de le fermer.
   - Ne jamais fermer un de ses programmes. Fermer les siens : par PID, après avoir vérifié la ligne de commande.
3. Utiliser seulement les copies de Claude :
   - `C:\Users\aurej\archipelago\Archipelago-research` (son `host.yaml` est à Claude) ;
   - `C:\Users\aurej\archipelago\BizHawk-research` ;
   - `C:\Users\aurej\archipelago\PopTracker-research` ;
   - la ROM `ie3_research\ie3_ogre_eu.3ds` (jeu 3DS).
   - **Avant et après** : copier la SaveRAM de recherche d'IE3 (dossier du cœur 3DS dans `BizHawk-research\`, à repérer au 1er lancement, #18) dans un dossier
     de sauvegarde, puis la remettre : charger un état réécrit la SaveRAM (leçon d'IE1).
4. Remplacer l'apworld de `Archipelago-research\custom_worlds` seulement quand son BizHawk Client est fermé.
5. Ne pas toucher à `C:\ProgramData\Archipelago` (celui de l'utilisateur) sauf demande explicite.

## 1. Seed
1. YAML d'IE3 (modèle de la release `dev` ou du clone), plus un 2e jeu simple (APQuest) si besoin.
2. Générer dans WSL :
   `cd ~/Coding/ArchipelagoRom/Archipelago && .venv/bin/python Generate.py --player_files_path <dossier> --outputpath <dossier>`.
3. Garder le zip et le `.apie3` hors du dépôt : scratchpad, ou `ie3_research\live\`.

## 2. Serveur et client
- Serveur dans WSL : `live_test.sh server <fichier .archipelago>` (port 38281). Le client Windows le voit par
  `localhost`.
- BizHawk de recherche avec la ROM et `connector_bizhawk_generic.lua`, ou bien ouverture du `.apie3` par le Launcher
  de recherche : `ArchipelagoLauncher.exe "<fichier .apie3>"`.
- Client en mode texte piloté depuis WSL (`live_test.sh client`, `to-client`, `logs`), ou client graphique (son
  journal est dans `Archipelago-research\logs\BizHawkClient_*.txt`).

## 3. Vérifier
- Lieu envoyé (coffre ouvert), objet reçu (inventaire), objet d'origine repris, rechargement sans doublon, lieux
  ouverts hors ligne renvoyés, objectif.
- DeathLink : `friend.py` (faux 2e joueur), dans les deux sens, sans écho.
- Pack PopTracker, **sans souris** (IE2 C79) : `poptracker.exe --load-pack ap_inazuma_eleven_3 --pack-variant standard
  --ap-host localhost:38281 --ap-slot Mark` (PopTracker de Claude, sauvegarder puis remettre
  `portable-config\PopTracker\PopTracker.json` et `pack-conf.json` : il est prêté à l'utilisateur), capture avec
  `winshot.ps1 -Process poptracker -Title ""`. Il ouvre l'onglet de la zone envoyée par le client.
- **Langues** : refaire au moins l'essai de base en anglais et en français.

## 4. Après
- Fermer ses programmes, par PID.
- Noter le résultat (C) dans `research/decisions.md`.
- Remettre le `host.yaml` de Claude s'il a été modifié pour l'essai.
