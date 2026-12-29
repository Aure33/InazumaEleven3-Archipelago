# Inazuma Eleven 3

**Development version: a first client exists and has been tried by the developer only. Not ready for a multiworld.**

## What is randomized?

The contents of the treasure chests, the story matches, the chapter completions and the gifts of the story are
checks. The original items of the chests are shuffled into the multiworld, as are the White boots, Big Bang, Jet
Stream and the pendant given by the story (the game gives them, then the client takes them back: keep it running).
The quest items given by the story, and the Inazuma National kit, stay with you. The world is for the European 3DS releases: *Team Ogre
Attacks!*, *Bomb Blast* and *Lightning Bolt*.

Chests that only appear after the end of the story, or in regions whose opening is not understood yet, are not
locations yet.

While the client is connected, a chest says which item it really holds and for whom.

## What items are progression?

- The **region maps** (Map of Nara, Map of Osaka, Map of Naniwa Land, Map of Fukuoka, Map of Okinawa): used from the
  bag, they open a region of the Japan map, with its chests.
- The **door keys** (Club room key, Gym key, Sweet shop key, Laboratory key): the game checks them in the bag at a
  locked door.

## Other options

- **Progressive Chapters** (on by default): a new chapter waits for one more Progressive Chapter item. The chapter
  starts, then its story stops until the item is received; you can walk and travel meanwhile. The client holds the story and
  releases it: if you saved while waiting, connect it to go on. When the chapter opens, BizHawk and the client say
  where to go: follow them, not the task shown by the game. If you already stand there, leave the map and come back.
- **Experience Multiplier**: the experience your players gain is multiplied (x1.25 to x5). Connect the client
  before playing: if experience was already gained since the game started, it applies after a restart.

- **Shop Checks**: the first purchase of the cheapest goods of each shop sends a check (the client must be running). The
  shop shows, in place of the name of a good still to buy, what it sends and to whom; once bought, the good has its own
  name again. The client also lists them when you come in.

- **Captain Chests**: adds the 31 chests of six places that only open once you beat a captain waiting on the map: Hokkaido,
  Kyoto, Ehime, Inazuma Station, Umbrella Junior High and Royal Academy. Which captain opens which place depends on your
  release. In *Team Ogre Attacks!*: Brainwashing (near the Football Federation Building, in Tokyo) opens Hokkaido, Otaku
  (Naniwa Land) opens Inazuma Station, Shuriken (Inazuma Station) opens Umbrella, Occult (Nara) opens Kyoto, Cloister
  Divinity (Kyoto) opens Royal Academy and Mary Times (Okinawa) opens Ehime. Nothing needed to go on is placed there.
  Without the option, these chests keep their own items.

- **Friendly Matches**: winning against All-Girls, Neo National, Big Waves, Desert Lions or Fire Dragon on the Extra
  Competition Route sends a check. Talk to Mr Firewill, near the entrance of the Raimon dormitory; from chapter 5 on,
  go back to Japan. Desert Lions and Fire Dragon open by beating the team before them. **Friendly Match Grades** adds
  checks for grade A (win by 3 goals or more) and S (win by 5 or more without conceding).
- **Friendly Match Extra Teams**: with Friendly Matches, 14 more teams send checks. The 13 captains of the Exhibition
  Route wait on the map from chapter 2 on; some need a region map, or a win against another captain. Team D is on the
  Mystery Competition Route, under Raimon Junior High. Nothing needed to go on is placed there.
- **Challenge Wins**: winning challenges (the mini-matches met at random while walking around) sends checks at 1, 3, 5,
  10, 15, 20, 25, 30, 40 and 50 wins; the option sets how many of these tiers are in your game. The game keeps the count
  in your save, so wins made while the client was closed count too. The story's challenges are left out.
- **Recruits**: recruiting players sends checks at 1, 2, 3, 5, 8, 10, 15, 20, 25 and 30 players; the option sets how many
  of these tiers are in your game. Use the Connection System (the terminal of the dormitory or of the team bus, from the
  middle of chapter 3 on): choose a player, pay in Friendship Points, then find the player on the map. The players the
  story gives you do not count. **Special Recruits** adds a check for each of three captains: Dolph Hensen, Bilal Kalil
  and Changsu Choi, recruited from their team with the machine of the dormitory.

## What does Death Link do?

With the option **Death Link**, every defeat sends a death to the other players: a match lost (friendly matches included)
and a challenge lost. Running away from a challenge and the defeats after which the story simply goes on send nothing.

A death you receive:
- during a match or a challenge makes you lose it 0-40;
- elsewhere depends on the option **Death Link Penalty**: `points` (default), you lose 20% of your Prestige and Friendship
  Points; `title_screen`, the game goes back to the title screen and you go on from your last save.

## Does it matter which release I play?

No: *Team Ogre Attacks!*, *Bomb Blast* and *Lightning Bolt* have the same checks, and the client recognises yours. The names
of the checks come from *Team Ogre Attacks!*, so with the other two:

- a chest or a shop good may be named after another item than the one you see. In a shop, the client lists the goods to buy
  under the names your game shows;
- 8 chests do not exist: their checks are sent by themselves during their chapter;
- the goal **team_ogre** cannot be reached.

## What is the goal?

The option **Goal** chooses it:

- **chapter** (default): the end of the chapter set by **Goal Chapter** (10, the default, is the whole story: beat Little
  Gigantes).
- **team_ogre**: beat Team Ogre once the story is over. Only with *Team Ogre Attacks!*: the other two releases do not have
  this match, and the client warns you. After the credits, talk to the person in the Central Park of Liocott Island who
  found a strange telephone. Then, in the future (use Canon's communicator from the bag to go there and back): go to
  Canon's house, in the residential area north of the street; talk to Professor Killard in his laboratory; go back to
  Canon's house for the tunnel key; and take the underground passage to Ogre Stadium.
