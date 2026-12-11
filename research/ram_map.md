# Carte mémoire d'Inazuma Eleven 3

Une ligne par élément, avec sa source. Statut : 🔍 hypothèse (lue dans le code ou reprise d'IE1 / IE2), 🟡 vu une fois
en jeu, ✅ au moins 2 essais concordants en jeu, dont un après rechargement de la partie. Procédure : skill `ram-diff`.

- **Offset** = offset dans le domaine « Main RAM » de BizHawk (ordres `read` / `write` de la télécommande).
- **Adresse DS** = 0x02000000 + offset (`trace.py`, code ARM).
- Version de référence : **à choisir** (D7 ; provisoirement Spark `BE8J`). Colonnes des autres versions : même
  adresse ? décalage ?

À retrouver en priorité (voir [lecons_ie1_ie2.md](lecons_ie1_ie2.md) §2, §6, §7) : inventaire, coffres ouverts, octets
libres sauvegardés (compteur des objets reçus), étape de l'histoire, compteur d'étapes, position du joueur, carte en
cours, copie de l'en-tête, scène en cours, **état du match (en match / fini : à valider par traçage et score serré,
IE1 C81)**, score et chrono, compteurs de Défis, points (motivation / amitié ou équivalents), recrues.

| Élément | Offset (Spark) | Adresse DS | Taille | Bomber | The Ogre | Statut | Comment trouvé | Date |
|---|---|---|---|---|---|---|---|---|
| Copie de l'en-tête de la cartouche (titre, code du jeu à +0x0C, révision à +0x1E) | `3FFE00` | `0x027FFE00` | 0x200 | même | même | 🔍 | Matériel DS, vrai pour tous les jeux ; vu dans IE1 (IE1 C46) | 2026-12-11 |

## États nommés de Claude

Dossier `ie3_research\states\` (ordres `save <nom>` / `load <nom>`). Un état par étape de l'histoire, nommé
`<version>_chXX_NN_<étape>` (ex. `spark_ch01_01_debut`).

| Nom | Version | Étape | Où | Remarque |
|---|---|---|---|---|
