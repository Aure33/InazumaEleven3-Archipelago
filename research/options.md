# Options du monde (#16)

La liste est celle d'IE1 / IE2, mêmes noms (D21, validée par l'utilisateur le 2026-12-12). Ce tableau dit où en est
chacune ; les détails de chaque option sont **à valider** au moment de son issue.

| Option / fonction | État | Ce qu'il faut pour IE3 |
|---|---|---|
| `goal_chapter` | fait | — |
| `exp_multiplier` | fait, essayé (C37), vu sur un vrai match (C45) | — |
| `shop_checks` | fait, essayé dans une boutique (C44) | renommer les articles (une écriture ne suffit pas, C47 : il faut intervenir dans le code) (boutiques dans le pack : faites) |
| `progressive_chapters` | codé pour les ch. 2 à 8 (C58, C61, C63, C65, C68, C72), désactivé par défaut tant qu'il n'est pas complet ; attentes des ch. 2 et 3 essayées avec le client (C59), celles des ch. 4 à 8 à la télécommande | points d'attente des ch. 9 et 10 (jouer chaque début de chapitre) ; (retour au Japon depuis Liocott : vérifié au ch. 5) |
| Dons de l'histoire (lieux) | fait (11 lieux, C56), un don essayé (C57) | — |
| `death_link` + `death_link_penalty` | à faire | chrono, notre score et fin de match trouvés (C46) ; écrire le chrono à 15:00 fait perdre (C49, piste pour infliger le DeathLink) ; reste à reconnaître une défaite, le score adverse et des scores serrés |
| `friendly_matches` + `friendly_match_grades` | à faire | parcours de compétition : où le jeu range victoires et notes |
| `challenge_wins` | à faire | compteur de Défis gagnés dans la sauvegarde |
| `recruits` + `special_recruits` | à faire | liste des amis en sauvegarde (fiches de 0x6C octets, C35) et lieux de recrutement |
| Coffres et boutiques qui annoncent l'objet | à faire | texte « You got … » en mémoire ; noms des articles (ci-dessus) |
| Fins d'après-jeu (`goal`) | à faire | Team Ogre du chapitre 11 (D25) |
| `story_techniques` | à voir (expérimental) | — |
