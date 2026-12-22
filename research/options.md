# Options du monde (#16)

La liste est celle d'IE1 / IE2, mêmes noms (D21, validée par l'utilisateur le 2026-12-12). Ce tableau dit où en est
chacune ; les détails de chaque option sont **à valider** au moment de son issue.

| Option / fonction | État | Ce qu'il faut pour IE3 |
|---|---|---|
| `goal_chapter` | fait | — |
| `exp_multiplier` | fait, essayé (C37), vu sur un vrai match (C45) | — |
| `shop_checks` | fait, essayé dans une boutique (C44) | renommer les articles (une écriture ne suffit pas, C47 : il faut intervenir dans le code) (boutiques dans le pack : faites) |
| `progressive_chapters` | fait pour les ch. 2 à 10, **activé par défaut** (D19) ; les neuf attentes essayées avec le client (C59, C76) | — |
| Dons de l'histoire (lieux) | fait (11 lieux, C56), un don essayé avec le client (C57), ceux du ch. 10 vus en jeu (C77) | — |
| `death_link` + `death_link_penalty` | codé (#47, D45), pas encore essayé avec le client | perdre un match, recevoir une mort en match et dehors, avec un 2e joueur (`tools/friend.py`) ; le retour à l'écran titre n'est qu'une hypothèse (C92) |
| `friendly_matches` + `friendly_match_grades` | fait pour 5 équipes (D35), essayé avec le client (C83) | équipes à objet et à ticket ([matchs_amicaux.md](matchs_amicaux.md)) |
| `friendly_match_extra_teams` | codé (D41), pas encore essayé avec le client | un capitaine battu à voir en jeu (C88) |
| `challenge_wins` | codé (D36), pas encore essayé avec le client | un Défi au hasard gagné à voir en jeu (C84) |
| `recruits` + `special_recruits` | codé (D37, D40), pas encore essayé avec le client | un joueur recruté à voir en jeu (C85) |
| Coffres et boutiques qui annoncent l'objet | codé (D38), pas encore essayé avec le client | ouvrir un coffre en jeu (C86) ; boutiques : liste dans le journal du client |
| Fin d'après-jeu (`goal: team_ogre`) | codée (#89), pas vue en jeu | battre Team Ogre au ch. 11, *Team Ogre Attacks!* seulement (C90, D43) |
| `story_techniques` | proposé : ne pas la faire (D46) | décision de l'utilisateur |
