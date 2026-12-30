# Changelog

This file lists the notable changes to the world. Versions follow `world_version` in
`worlds/inazuma_eleven_3/archipelago.json`. The `Unreleased` section becomes the notes of the `dev` pre-release.

## Unreleased

- PopTracker pack: a new counter, next to the chapter reached, shows how many **Progressive Chapter** items you received.
  Works with the seeds already generated.
- New option **Captain Chests** (off by default): the 31 chests of Hokkaido, Kyoto, Ehime, Inazuma Station, Umbrella Junior
  High and Royal Academy become checks. These places open once you beat a captain of the Exhibition Route. Nothing needed
  to go on is placed there. Tried in game in Hokkaido. Needs a new seed, and the new PopTracker pack.
- Fixed: with **Friendly Match Extra Teams**, the captains of Shuriken and Umbrella were expected without the Map of Naniwa
  Land. Nothing needed is ever placed there, so no seed was blocked.
- **Shop Checks**: in a shop, each good still to buy now shows **what it sends and to whom** in place of its name, as in
  the first two games. Works with the seeds already generated.
- **Progressive Chapters**: when a chapter opens, BizHawk and the client now say **where the story goes on** (for chapter 2,
  the Raimon dormitory, even though the game still asks you to go to the pitch), and when you have to leave the map and
  come back. Works with the seeds already generated.
- PopTracker pack: the pack to download now shows the **maps of the rooms**; there is nothing to add from your ROM.
- Fixed: with **Death Link**, a death received in the first half of a match cut in two by a scene (the final) was sent
  back at the end of the match. The second half is now lost at once too, and nothing is sent back.
- Fixed: with **Shop Checks**, the goods of most shops outside Inazuma were those of another shop, so buying them sent
  nothing. Every shop now has its own goods. Generate a new seed to get this fix.
- Fixed: the 6 chests of Raimon's **Main Building** are no longer checks, because the game keeps its door closed until the
  end of the story, and the chests of the **Raimon Gym** and behind it now wait for chapter 4. The 3 chests and the shop of
  **Inazuma Station**, open only after a win against a captain, are no longer checks either. Some seeds could not be
  finished. Generate a new seed to get this fix.
- Options **Death Link** and **Death Link Penalty** (off by default): a match or a challenge lost sends a death; a death
  received makes you lose the match being played, or else costs 20% of your points or a return to the title screen. Tried
  in game with a second player. Running away from a challenge sends nothing.
- *Bomb Blast* and *Lightning Bolt*: the client now knows their own chests, shops and captains. Before, the wrong item
  could be taken back from 61 chests, and 8 chests and some shop goods could never be checked. Tried in
  game with *Bomb Blast*.
- Option **Goal**: `team_ogre` asks for the match against Team Ogre after the story, only in *Team Ogre Attacks!*. The
  default stays the end of a chapter. Tried in game to the end.
- PopTracker pack: each chest is now at its place on the map of its room.
- Option **Friendly Match Extra Teams** (off by default): with Friendly Matches, the 13 captains of the Exhibition Route
  and Team D are checks too. Tried in game with one captain.
- Fixed: 50 chests and 6 shops were expected too early or with the wrong region map (Inazuma Hospital, Tower, Hobbes's
  Hut, the Italian area of Liocott, Osaka / Naniwa Land...); some seeds could not be finished. Four chests that need a
  win against a captain (Umbrella Junior High, Royal Academy) are no longer checks.
- Options **Friendly Matches** and **Friendly Match Grades** (off by default): beating 5 teams of the Extra Competition
  Route sends checks, and grades A and S can send more. The PopTracker pack has a **Friendly** tab.
- Option **Challenge Wins** (0 to 10 tiers, 0 by default): winning 1, 3, 5… up to 50 random challenges sends checks. The
  PopTracker pack has a **Challenges** tab.
- A **chest** now says which Archipelago item it holds and for whom. In a **shop**, the client lists what each good still to
  buy will send, and BizHawk shows what every check held.
- Option **Recruits** (0 to 10 tiers, 0 by default): recruiting 1, 2, 3, 5… up to 30 players sends checks. Option
  **Special Recruits** (off by default): the captains of Big Waves, Desert Lions and Fire Dragon are checks. The
  PopTracker pack has a **Recruits** tab.
- Five more **story matches** are checks: Neo National, Team D, The Empire, Team Ogre (chapter 8) and Team Zoolan.
- Option **Progressive Chapters** (on by default): a new chapter waits for one more Progressive Chapter item. Chapters
  2 to 10 wait. All nine waiting points tried in game with the client.
- **Story gifts** are checks (11 of them, up to chapter 10). The White boots, Big Bang, Jet Stream and the pendant of
  your choice go to the multiworld and the client takes the story's copy back; quest items and the kit stay with you.
  Tried in game with the client for the White boots; those of chapter 10 were seen in the game without it.
- Option **Shop Checks** (0 to 8 goods per shop): the first purchase of a good sends a check (tried in one shop). The
  shop does not show what it sends yet. The PopTracker pack has a **Shops** tab.
- Fixed: the Launcher did not recognise the `.apie3` file.
- Option **Experience Multiplier** (x1.25 to x5): the client multiplies the experience your players gain. Connect the client
  before playing: a change made after experience was already gained waits until the game is restarted.
- **PopTracker pack** (`inazuma_eleven_3_poptracker.zip`, built by `tools/build_poptracker.py`): chests by room, story
  matches and chapter ends, keys and region maps, availability from the logic, autotracking; it follows the area you are
  in (the client stores the current map and chapter in the server's data storage). No room pictures yet.
- First world for *Inazuma Eleven 3: Team Ogre Attacks!* (European 3DS release): the treasure chests of the story,
  the story matches and the chapter completions are checks; region maps and door keys are progression; option
  **Goal Chapter** (10 = the whole story, beat Little Gigantes).
- First BizHawk client for the 3DS game (BizHawk's 3DS core): received items go to the bag or the points, story
  matches, chapter completions and opened chests are sent, the goal is detected (tried on the real ending). Tried by the
  developer only.
- **`.apie3` launch file**: opening it in the Launcher copies your own ROM (about 2 GiB; delete the copy after the
  multiworld), starts BizHawk with the connector script and the BizHawk Client. The ROM is checked by its header (the
  three European cartridges are accepted).
