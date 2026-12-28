# Carte mémoire d'Inazuma Eleven 3

Une ligne par élément, avec sa source. Statut : 🔍 hypothèse (lue dans le code ou reprise d'IE1 / IE2), 🟡 vu une fois
en jeu, ✅ au moins 2 essais concordants en jeu, dont un après rechargement de la partie. Procédure : skill `ram-diff`.

- **Jeu de référence : la 3DS européenne *Team Ogre Attacks!* (`AXGP`, D10)**.
- **Convention (#18, D15)** : domaine **`FCRAM`** du cœur Encore ; une adresse = **offset dans la FCRAM** (ce que
  prennent `remote.py read/write/dump/watch`, ce qu'affiche `ram_diff.py`, ce que lira le client). Pointeur du jeu
  vers le tas linéaire (0x14xxxxxx) → offset FCRAM = pointeur − 0x14000000 (hypothèse, C12).
- Zones utilisées (C12) : 0–0x2E Mio (tas) et 0x6B–0x7F Mio (code `.text` 0x7AA1000, `.rodata` 0x7A57000, module
  `ina_main3ogre.cro` vers 0x6FCE000). Adresses identiques après un redémarrage complet et en français.
- **Pas de traçage** sur ce cœur (C11) : ordre `watch` + lecture du code ARM11.
- Les adresses DS (domaine « Main RAM », `0x02…`) des ROM japonaises ne servent qu'à comprendre ; elles ne valent pas
  pour la 3DS.

À retrouver en priorité (voir [lecons_ie1_ie2.md](lecons_ie1_ie2.md) §2, §6, §7) : inventaire, coffres ouverts, octets
libres sauvegardés (compteur des objets reçus), étape de l'histoire, compteur d'étapes, position du joueur, carte en
cours, copie de l'en-tête, scène en cours, **état du match (en match / fini : à valider par traçage et score serré,
IE1 C81)**, score et chrono, compteurs de Défis, points (motivation / amitié ou équivalents), recrues.

| Élément | Domaine | Adresse (Team Ogre Attacks! EU) | Taille | Statut | Comment trouvé | Date |
|---|---|---|---|---|---|---|
| **Étape de l'histoire** (variable de script 65541 : chapitre × 10 000 + étape) | FCRAM | **0x72D5018** | 4 (u32) | ✅ | 0 à l'écran titre, 10010 au début de la partie, 10040 au contrôle de Mark (`watch` sur une nouvelle partie, 2 lancements) ; la ROM concorde : `eve31010000` règle 10010, `eve32010010` 10040 (C25) | 2026-12-12 |
| Variable de script n (ex. 65591 : drapeaux des conversations du chapitre 1) | FCRAM | 0x72D5018 + 4 × (n − 65541) | u32 | ✅ | 65591 = 126 puis 127 à la conversation manquante, puis la scène suivante (C52) | 2026-12-13 |
| Quête d'après la fin (variable 65587) | FCRAM | **0x72D50D0** | u32 | ✅ | bits 1, 32, 2, 4, 8 puis **16 = Team Ogre battue** ; 0 après la fin de l'histoire (C90), vu en jeu ; 64 = bouton des égouts, 128 = porte du tunnel (C94) | 2026-12-22 |
| **Inventaire** : quantité de l'objet n | FCRAM | **0x72E7B10** + n | 1 octet par objet, n = 0–1023 | ✅ | 7 objets du début (Raimon kit, F-Basic, 3 formations B-, F-Three Top, F-Death Zone 2) à 1 sur 3 photos de 2 lancements ; écrire `05 03` aux objets 1 et 2 → « Mineral water 5 », « Sports drink 3 » dans le sac (C26) | 2026-12-12 |
| **Points de prestige** / **d'amitié** | FCRAM | **0x72E7F30** / **0x72E7F34** | u32 chacun | ✅ | 100 et 10 au menu ; écrire 1234 et 56 → affichés au menu (C26). Juste après l'inventaire, comme IE2 | 2026-12-12 |
| **Coffre n ouvert** | FCRAM | **0x72DEA40** + n // 8, bit n % 8 (nombre de coffres u32 = 1024 à 0x72DEA38) | 1 bit, 1024 coffres | ✅ | Même forme qu'IE2 (u32 1024 puis 128 octets) ; bit posé par écriture, sauvegarde en jeu, redémarrage, Continue : relu (C26). Vrais coffres 3 et 4 ouverts en jeu (C39) | 2026-12-13 |
| **Compteur des objets reçus** (octets libres sauvegardés) | FCRAM | **0x72DEABE** | u16 | ✅ | Octets 126–127 de la table des coffres = coffres 1008–1023, posés nulle part (les seuls octets libres voisins, C26). `AD DE` écrit, sauvegarde en jeu, redémarrage, Continue : relu `AD DE` | 2026-12-12 |
| Points ouverts de la carte générale | FCRAM | 0x72DEAC4 à 0x72DEB3C, un octet utile tous les 8 | bits | 🟡 | Bits allumés aux étapes d'ouverture lues dans les scripts, dans 229 états (C87) ; le n° exact du bit de chaque point n'est pas établi | 2026-12-22 |
| **Scène occupée** | FCRAM | **0x72DEA18** | u32 | ✅ | 1 pendant les scènes et dialogues de l'ouverture, 0 au contrôle de Mark et menu ouvert (photos de 2 lancements, puis `watch` sur une nouvelle partie) ; même motif qu'IE1 C71 (C26) | 2026-12-12 |
| **Étape de scène** | FCRAM | **0x72DEA30** | u32 | ✅ | 2, 3, 4, 1 pendant les scènes, 0 au contrôle (même essai) ; aiguillage lu dans le code, 5 = appliquer le changement d'écran demandé (C93) | 2026-12-12 |
| Partie chargée ? | FCRAM | 0x72DEA28 | u32 | 🔍 | 0 à l'écran titre, 1 après la 1re scène ; 0 juste après Continue | 2026-12-12 |
| **Table des articles** (`item.dat`, fiches brouillées, sans celles qui n'ont pas de nom) | FCRAM | **0x12B3400** ; *Bomb Blast* et *Lightning Bolt* : 0x12B2280 | 44 par fiche | ✅ | nom récrit → affiché dans la boutique (C104) ; même place après redémarrage et en français | 2026-12-28 |
| **Fiche d'un joueur de l'équipe**, emplacement s (0 = premier de la liste) | FCRAM | **0x12BFF80** + 0x6C × s | 0x6C par joueur | ✅ | bissection par écriture : 31 à 0x12BFF80 → « Experience 31 » au menu (C35) | 2026-12-12 |
| — Expérience totale | FCRAM | fiche + 0x00 | u32 | ✅ | écrit 30 → 31 / 45 (menu de Mark), 7 (Nathan, emplacement 1), 9 (Kevin, 2) ; le niveau ne suit pas tout seul | 2026-12-12 |
| — PV / PT actuels | FCRAM | fiche + 0x34 / + 0x36 | u16 chacun | 🟡 | égaux au menu sur 4 joueurs (36 / 94 Mark, 16 / 59 Nathan) ; pas écrits | 2026-12-12 |
| — Niveau | FCRAM | fiche + 0x4A | u8 | ✅ | écrire 9 → « Lv. 9 » au menu (Mark et Nathan) ; les caractéristiques affichées ne changent pas | 2026-12-12 |
| **Fiche de jeu d’un joueur** (22 fiches) : caractéristiques et PV / PT | FCRAM | **0x12BC3D8** + 0x98 × i | 0x98 ; +0x14 : PV, PT, PV max, PT max (u16) ; +0x1C : tir, physique, contrôle, garde, vitesse, endurance, cran (7 u8), répétés à +0x23 | 🟡 | écrit 500 et 200 sur les 22 fiches → affiché au menu avant et pendant le match 12 (C67) ; un seul lancement | 2026-12-15 |
| **Fiche des joueurs pendant un match** (nos 13, puis les adversaires) | FCRAM | **0xCB8858** + 0x98 × i | comme 0x12BC3D8 | 🟡 | caractéristiques écrites, prises en compte dans le match contre *The Empire* (C103) ; 0x12BC3D8 n'est pas relu pendant un match | 2026-12-23 |
| Position de Mark | FCRAM | ? | | 🔍 | Pas trouvée : la caméra (0x7B18 œil, 0xE504 matrice de vue) et les os de Mark dans un anneau d'animation (0x940000–0x9C0000, sans adresse fixe) sont connus, pas la vraie position (C30). Pas utile au client de la v1 | 2026-12-12 |
| Carte en cours (texte `mrXXyYY`, vide à l'écran titre)  | FCRAM | 0x72DF008 | 8 | ✅ | 6 cartes différentes relues dans 6 états (`mr02b05`, `mr02b08`, `mr02i01`, `mr07b03`, `mr19b01`), vide à l'écran titre, titres de carte concordants (C13, C50) | 2026-12-13 |
| Carte en cours — copie | FCRAM | 0x72DF3B8 | 8 | ✅ | 6 cartes différentes relues dans 6 états (`mr02b05`, `mr02b08`, `mr02i01`, `mr07b03`, `mr19b01`), vide à l'écran titre, titres de carte concordants (C13, C50) | 2026-12-13 |
| Instruction « copie du gain d'expérience » (`mov r4, r2` = `02 40 A0 E1`), remplacée par `exp_multiplier` | FCRAM | 0x6FD9F2C | 4 | ✅ | module `ina_main3ogre.cro` + 0xBF2C (C36) ; x2 écrit à la main puis par le client, gain doublé ; agit seulement avant la 1re exécution ou après un chargement d'état (C37) | 2026-12-13 |
| **Match : temps écoulé** (copie à +4) | FCRAM | **0x72E7A60** | u32, 1/30 s | ✅ | 3 moments au chrono connu du match 36, rejoué 2 fois (C46) | 2026-12-13 |
| **Match : notre score** | FCRAM | **0x72E7AE8** | u8 | ✅ | 0 → 1 au but ; écrire 1 avant le coup d'envoi → « You won! » (C46) ; tableau à 1-0 en 2e mi-temps sur 2 matchs complets (C53) | 2026-12-13 |
| Match : score adverse | FCRAM | 0x72E7AE9 | u8 | ✅ | 0 → 1 au but de The Kingdom, tableau à 8-1 (C75) ; lu à 1 quand le tableau affichait 1 pour l'adversaire (Big Waves), 0 avant ; donc notre score = u8 à 0x72E7AE8 (C53) | 2026-12-13 |
| Match : phase (0 avant le match, 1 1re mi-temps, 2 mi-temps ou match au but terminé, 3 avant la 2e, 4 2e mi-temps, 5 match complet fini) | FCRAM | 0x72E7AE0 | u8 | ✅ | photos et lectures du match 36 et de 2 matchs complets ; reste à 0 après « Run away » ; vu aussi sur deux défaites de matchs complets, phase 5 (C93) ; avant C93, pas vu sur une défaite d'un match complet (C46, C53) | 2026-12-13 |
| **Mode du jeu** | FCRAM | **0x72DEA00** | u32 | ✅ | 131 carte, 54 match, 0 écran titre (reste à 131 après un retour au titre demandé par le client) ; 229 états (C92), plusieurs matchs en jeu (C93) | 2026-12-22 |
| **Changement d'écran demandé** | FCRAM | **0x72DEA04** | u32 | ✅ | lu à l'étape de scène 5 (0x72DEA30) ; 1 = écran titre (C93) | 2026-12-22 |
| **Match : résultat** (variable 65545) | FCRAM | **0x72D5028** | u32 | ✅ | 0 en match, 1 gagné, 3 non gagné (vu quelques secondes après deux défaites) ; rien si la défaite finit la partie (C93) | 2026-12-22 |
| Match : genre (variable 65546) | FCRAM | 0x72D502C | u32 | ✅ | 1 carte, 2 scène du moteur de match, 3 match, 4 amical (C92, C93) | 2026-12-22 |
| Match : scène à reprendre ensuite (variable 65562) | FCRAM | 0x72D506C | u32 | 🟡 | non nulle pendant un match de l'histoire ou amical (C92) | 2026-12-22 |
| **Défis** : joués / gagnés / perdus / fuites | FCRAM | 0x72E7FAC / **0x72E7FB0** / 0x72E7FB4 / 0x72E7FB8 | u32 chacun | ✅ | 235 états : joués = gagnés + perdus, +1 à chaque Défi de l'histoire (C84) ; un Défi au hasard gagné, perdu et fui vus en jeu (C94) | 2026-12-22 |
| **Joueurs recrutés** | FCRAM | **0x72E81CC** + fiche // 8, bit fiche % 8 | 323 octets | ✅ | 235 états : exactement les joueurs de l'histoire, Direm à 30750 (C85) ; Ryan Ferry recruté et Canon Evans (1272, quête d'après la fin) vus en jeu (C94) | 2026-12-22 |
| **Messages de récompense** : 6 pointeurs par langue (anglais / français / allemand) | FCRAM | **0x78C4F94** / 0x78C5D18 / 0x78C6A9C | 6 × u32 | ✅ | mêmes octets dans 238 états, trois versions (C86) ; changé en jeu, en anglais (C94) | 2026-12-22 |
| **Parcours de compétition** *k* (0–9) : u16 par case, puis masque des équipes connues à +0x48 | FCRAM | **0x72E8718** + 0x58 × *k* | 0x58 par parcours | ✅ | 10 états, de 20150 à 110200 : conforme aux commandes `0x40BE` (C81) ; victoires << 5 \| note, 7 matchs (C82) | 2026-12-22 |

## Langues et versions (#11, C27)

Vérifié en jeu le 2026-12-12 : **mêmes adresses** pour l'étape (0x72D5018), la carte en cours (0x72DF008), la table des
coffres (0x72DEA38 / 0x72DEA40), le compteur libre (0x72DEABE), la scène (0x72DEA18 / 0x72DEA30), l'inventaire
(0x72E7B10) et les points (0x72E7F30 / 0x72E7F34) :
- *Team Ogre Attacks!* **en français** (`CFGSystemLanguage` 2, état `ogre_ch01_01_futur_fr`) : lectures identiques, écriture
  dans l'inventaire → « Eau minérale 7 » au sac ;
- ***Bomb Blast*** (`AXBP`, empreinte BizHawk `D8FDAA1E534615722D4D27DC2F50DCDF`) : nouvelle partie ; étape 10050 puis
  10070 au contrôle, carte `mr88b02`, même inventaire de départ, écriture → « Mineral water 4 » au sac ;
- ***Lightning Bolt*** (`AXSP`, `8B14A79B9726D0D62AB903F99CCC7831`) : nouvelle partie ; étape 10050, carte `mr24b02`,
  même inventaire de départ, table des coffres, points et scène aux mêmes adresses (contrôle pas encore atteint).

## États nommés de Claude

Dossier `ie3_research\states\` (ordres `save <nom>` / `load <nom>`). Un état par étape de l'histoire, nommé
`<version>_chXX_NN_<étape>` (ex. `ogre_ch01_01_debut`).

| Nom | Version | Étape | Où | Remarque |
|---|---|---|---|---|
| `ogre_00_titre` | Team Ogre Attacks! EN | écran titre (« New Game ») | — | réglages D16 |
| `ogre_ch01_01_futur` | Team Ogre Attacks! EN | ch. 1, étape 10040, contrôle de Mark (nom « AP ») | `mr88b41` Future - Street | |
| (SaveRAM de recherche) | Team Ogre Attacks! EN | ch. 1, étape 10040, sauvegarde en jeu « a[ » | `mr88b41` | coffre 1 (bit) posé et compteur `AD DE` écrits avant la sauvegarde (C26) |
| `bomb_00_titre` / `bolt_00_titre` | Bomb Blast / Lightning Bolt EN | écran titre (New Game) | — | |
| `bomb_ch01_01_foret` | Bomb Blast EN | étape 10070, contrôle (Helio) | `mr88b02` « ??? » | |
| `ogre_ch01_01_futur_fr` | Team Ogre Attacks! FR (`CFGSystemLanguage` 2) | idem | `mr88b41` Futur - Rue | ne se charge qu'en français (C14) |
| `ogre_match36_duel` / `ogre_match36_gagne` | Team Ogre Attacks! EN | match 36, duel à 12:00 / « You won! » 1-0 | stade de la rivière | pour le match en mémoire (C45, C46) |
