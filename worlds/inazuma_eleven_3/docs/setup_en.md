# Inazuma Eleven 3 Setup Guide

**Development version: tried by the developer only.** How to play the European 3DS game in BizHawk (its 3DS core,
Encore) with the BizHawk Client of Archipelago.

## Required software

- [Archipelago](https://github.com/ArchipelagoMW/Archipelago/releases) 0.6.8 or later.
- [BizHawk](https://tasvideos.org/BizHawk/ReleaseHistory) 2.10 or later (3DS core Encore, OpenGL 4.3).
- Your own decrypted copy of *Inazuma Eleven 3* (Europe), dumped from your cartridge: *Team Ogre Attacks!*, *Bomb Blast*
  or *Lightning Bolt*.

## Playing

1. Put `inazuma_eleven_3.apworld` in the `custom_worlds` folder of Archipelago.
2. Generate and host the multiworld. You receive a `.apie3` file.
3. In the Archipelago Launcher, use "Open Patch" and choose your `.apie3` file. The first time, it asks for your ROM
   (the decrypted `.3ds` dump of your European cartridge, any of the three games). It then copies the ROM (about 2 GiB,
   a few seconds), starts BizHawk with the connector script, and opens the BizHawk Client. You can delete the copy once
   the multiworld is over.
   (Without the launch file: open your ROM in BizHawk, then **Tools > Lua Console > Script > Open Script** and choose
   `connector_bizhawk_generic.lua` in the `data/lua` folder of Archipelago, then start **BizHawk Client**.)
4. Start a **new game**: the items received are kept in your save, so a game played before Archipelago would mix up.

## Tracker (optional)

Put `inazuma_eleven_3_poptracker.zip` in the `packs` folder of [PopTracker](https://github.com/black-sliver/PopTracker),
open the pack and connect it to the room. It shows the chests where they stand in each room, the story matches and
chapter ends, and the checks of your options (**Shops**, **Friendly**, **Challenges** and **Recruits** tabs), with the
door keys and region maps you hold. It follows the area you are in.

The room maps of the released pack are grey boxes: they are images of the game, which cannot be distributed. To get
them, add them from your own ROM (the ROM is only read, and nothing is sent anywhere):

1. Download `inazuma_eleven_3_poptracker.zip` (do not put it in PopTracker yet).
2. Open the Archipelago Launcher and click **Inazuma Eleven 3 PopTracker maps** (with the world installed).
3. Pick your decrypted `.3ds` dump (any of the three games), then pick the zip.
4. It writes `inazuma_eleven_3_poptracker_maps.zip` next to the zip. Put that one in the `packs` folder of PopTracker
   instead of the first, and reopen PopTracker.

Do this again for each new version of the pack. Do not share the pack with the maps: it contains images of the game.
