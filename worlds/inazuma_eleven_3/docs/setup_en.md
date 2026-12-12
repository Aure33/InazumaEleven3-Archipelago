# Inazuma Eleven 3 Setup Guide

**Development version: tried by the developer only.** How to play the European 3DS game in BizHawk (its 3DS core,
Encore) with the BizHawk Client of Archipelago.

## Required software

- [Archipelago](https://github.com/ArchipelagoMW/Archipelago/releases) 0.6.8 or later.
- [BizHawk](https://tasvideos.org/BizHawk/ReleaseHistory) 2.10 or later (3DS core Encore, OpenGL 4.3).
- Your own decrypted copy of *Inazuma Eleven 3: Team Ogre Attacks!* (Europe), dumped from your cartridge.

## Playing (no launch file yet)

1. Put `inazuma_eleven_3.apworld` in the `custom_worlds` folder of Archipelago.
2. Open your ROM in BizHawk, then **Tools > Lua Console > Script > Open Script** and choose
   `connector_bizhawk_generic.lua` in the `data/lua` folder of Archipelago.
3. Start **BizHawk Client** from the Archipelago Launcher and connect to the room.
4. Start a **new game**: the items received are kept in your save, so a game played before Archipelago would mix up.
