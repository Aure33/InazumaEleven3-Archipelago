# Carte mémoire d'Inazuma Eleven 3

Une ligne par élément, avec sa source. Statut : 🔍 hypothèse (lue dans le code ou reprise d'IE1 / IE2), 🟡 vu une fois
en jeu, ✅ au moins 2 essais concordants en jeu, dont un après rechargement de la partie. Procédure : skill `ram-diff`.

- **Jeu de référence : la 3DS européenne *Team Ogre Attacks!* (`AXGP`, D10)**. Domaine mémoire et forme des
  adresses du cœur 3DS de BizHawk : **à établir** (#18) ; mettre ici la convention dès qu'elle est connue.
- Les adresses DS (domaine « Main RAM », `0x02…`) des ROM japonaises ne servent qu'à comprendre ; elles ne valent pas
  pour la 3DS.

À retrouver en priorité (voir [lecons_ie1_ie2.md](lecons_ie1_ie2.md) §2, §6, §7) : inventaire, coffres ouverts, octets
libres sauvegardés (compteur des objets reçus), étape de l'histoire, compteur d'étapes, position du joueur, carte en
cours, copie de l'en-tête, scène en cours, **état du match (en match / fini : à valider par traçage et score serré,
IE1 C81)**, score et chrono, compteurs de Défis, points (motivation / amitié ou équivalents), recrues.

| Élément | Domaine | Adresse (Team Ogre Attacks! EU) | Taille | Statut | Comment trouvé | Date |
|---|---|---|---|---|---|---|

## États nommés de Claude

Dossier `ie3_research\states\` (ordres `save <nom>` / `load <nom>`). Un état par étape de l'histoire, nommé
`<version>_chXX_NN_<étape>` (ex. `ogre_ch01_01_debut`).

| Nom | Version | Étape | Où | Remarque |
|---|---|---|---|---|
