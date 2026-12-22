# Matchs amicaux : les parcours de compétition (#48)

Lu dans la ROM (*Team Ogre Attacks!*, anglais) et dans les états sauvegardés, le 2026-12-22 (C81). **Aucun match amical
n'a encore été joué** : victoires, notes et cases ouvertes par une victoire restent à voir en jeu.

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
| 7, 8 | Desert Lions, Fire Dragon | en battant la précédente (hypothèse, comme IE2) |
| 9 | Asia United | objet *Memories of Asia* (37) |
| 12 | Queen’s Knights | **après la fin** (`32110100`) |
| 13 à 18 | The Empire, Unicorn, Orpheus, The Kingdom, Little Gigantes, Team Zoolan | après la fin, en battant la précédente (hypothèse) |

Parcours 1 : Farm, Otaku, Shuriken, Umbrella, Mary Times, Wild (cases 1 à 6) ; Brainwashing, Alpine, Occult, Cloister
Divinity, Royal Academy, Fauxshore, Kirkwood (cases 9 à 15). Cartes et chapitres des capitaines : à lire.

Parcours 2 : Team D (case 1, scène `32061730`, ch. 6), puis, avec le ticket de l'équipe : Royal Academy Rdx. (2), Zeus (3),
Fallen Zeus (4), Gemini Storm (7), Epsilon (8), Advanced Epsilon (9), The Genesis (10), Team Ogre (11, ticket utile à
partir de 110200, après la fin).

## Mémoire
Parcours *k* = FCRAM `0x72E8718 + 0x58 × k` (IE2 : 0x54 par parcours, même forme) :
- `+ 2 × case` : u16 par case. Vaut 2 pour une case qui attend son objet ou son capitaine. IE2 : victoires = valeur >> 5,
  note = 5 bits du bas (0–3 sans lettre, 4–7 B, 8–11 A, 12–15 S), **à confirmer en jeu** ;
- `+ 0x48` : masque des équipes connues (bit = case) ;
- `+ 0x50` : cases jouables chez IE2 ; toujours 0 dans nos états, où rien n'a été joué.

Lu avec `research/scripts/state_ram.py routes <état>` sur 10 états, de 20150 à 110200 : les valeurs suivent exactement la
commande `0x40BE` des scripts : `(case, parcours)` = équipe connue, `(case, parcours, 0, 1)` = case en attente (2),
`(case, parcours, 0 puis 1, 0)` = ouverte par un objet ou un capitaine.
