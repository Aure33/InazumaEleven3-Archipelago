# Matchs amicaux : les parcours de compétition (#48)

Lu dans la ROM (*Team Ogre Attacks!*, anglais) et dans les états sauvegardés (C81), puis essayé en jeu contre All-Girls et
Big Waves (C82), le 2026-12-22.

## Tables
`logic/PracticeGame0F.dat` … `9F` : 34 fiches de 94 octets par parcours : u16 sorte (258 = récompense, 1 / 3 / 257 / 259
= équipe), u16 n° de case, u16 x, u16 y, u16 ?, u16 équipe ou récompense, nom (+12), puis à la fin les cases voisines.
Noms des parcours : `logic/BattleRouteTitle.dat`.

| Parcours | Nom | Ouvert par |
|---|---|---|
| 0 | Mr Firewill's Extra Competition Route | scène `32021000` (ch. 2) |
| 1 | Exhibition Route | capitaines à battre (`36…26`), case par case |
| 2 | Mystery Competition Route | scène `32050400` (ch. 5) ; presque toutes les équipes demandent un ticket |
| 3 à 5, 7 à 9 | « Ultimate Tournament » | scène `32110100`, **après la fin** |
| 6 | Dream Ultimate Tournament | capitaines à battre, **après la fin** |

Parcours 0 :

| Case | Équipe | Quand |
|---|---|---|
| 1 | All-Girls | ch. 2 (`32021000`) |
| 2 | Neo National | ch. 4 (`32040500`) |
| 3 | Adv. Neo National | objet *Warriors’ Pride* (36) |
| 6 | Big Waves | ch. 5 (`32050400`) |
| 7, 8 | Desert Lions, Fire Dragon | en battant la précédente (vu pour Desert Lions, C82) |
| 9 | Asia United | objet *Memories of Asia* (37) |
| 12 | Queen’s Knights | **après la fin** (`32110100`) |
| 13 à 18 | The Empire, Unicorn, Orpheus, The Kingdom, Little Gigantes, Team Zoolan | après la fin, en battant la précédente (hypothèse) |

Parcours 1, « Exhibition Route » (C88) : chaque capitaine attend sur sa carte dès l'étape 21100 et accepte sans condition ; le
battre inscrit son équipe au parcours et ouvre parfois un endroit de la carte générale (C87). Un robot devant la salle du
club de Raimon (`mr19b01`) montre l'avancée et permet de rejouer.

| Case | Équipe | Carte du capitaine | Pour y aller | Le battre ouvre |
|---|---|---|---|---|
| 1 | Farm | `mr02b12` | – | |
| 2 | Otaku | `mr13b02` Naniwa Land | *Map of Naniwa Land* | gare d'Inazuma |
| 3 | Shuriken | `mr02b07` gare | battre Otaku (C96) | Umbrella |
| 4 | Umbrella | `mr08b01` | battre Shuriken | |
| 5 | Mary Times | `mr15b01` | *Map of Okinawa* | Ehime |
| 6 | Wild | `mr12b03` | battre Mary Times | |
| 9 | Brainwashing | `mr20b05` | – | Hokkaido |
| 10 | Alpine | `mr10b01` | battre Brainwashing | |
| 11 | Occult | `mr09b02` | *Map of Nara* | Kyoto |
| 12 | Cloister Divinity | `mr11b02` | battre Occult | Royal Academy |
| 13 | Royal Academy | `mr03i01` | battre Cloister | |
| 14 | Fauxshore | `mr14b01` | *Map of Fukuoka* | forêt du Fuji |
| 15 | Kirkwood | `mr16b40` | battre Fauxshore | laboratoire |

Le parcours 2 se joue auprès du robot sous Raimon (`mr07i01`, dès 21100). Récompenses utiles : *Gym key* (parcours 0, après Adv.
Neo National), *Laboratory key* (parcours 1, après Kirkwood).

Cases du parcours 1 : Farm, Otaku, Shuriken, Umbrella, Mary Times, Wild (cases 1 à 6) ; Brainwashing, Alpine, Occult, Cloister
Divinity, Royal Academy, Fauxshore, Kirkwood (cases 9 à 15).

Parcours 2 : Team D (case 1, scène `32061730`, ch. 6), puis, avec le ticket de l'équipe : Royal Academy Rdx. (2), Zeus (3),
Fallen Zeus (4), Gemini Storm (7), Epsilon (8), Advanced Epsilon (9), The Genesis (10), Team Ogre (11, ticket utile à
partir de 110200, après la fin).

## Mémoire
Parcours *k* = FCRAM `0x72E8718 + 0x58 × k` (IE2 : 0x54 par parcours, même forme) :
- `+ 2 × case` : u16 par case. Vaut 2 pour une case qui attend son objet ou son capitaine. Victoires = valeur >> 5,
  note = 5 bits du bas (4 B, 8 A, 12 S), comme IE2 ✅ (C82) ;
- `+ 0x48` : masque des équipes connues (bit = case) ;
- `+ 0x50` : cases jouables, calculées à l'ouverture du parcours et après une victoire (0 avant la première visite).

Lu avec `research/scripts/state_ram.py routes <état>` sur 10 états, de 20150 à 110200 : les valeurs suivent exactement la
commande `0x40BE` des scripts : `(case, parcours)` = équipe connue, `(case, parcours, 0, 1)` = case en attente (2),
`(case, parcours, 0 puis 1, 0)` = ouverte par un objet ou un capitaine.
