# Roadmap

The aim is an [Archipelago](https://archipelago.gg) world for *Inazuma Eleven 3* on **Nintendo 3DS
(European release)**, starting with *Team Ogre Attacks!* (`AXGP`; English, French, German). It is played in BizHawk
(3DS core *Encore*) with the generic BizHawk Client and **without patching the ROM**. The Japanese DS releases (*Spark*,
*Bomber*, *The Ogre*) are only a reference.

It follows the [Inazuma Eleven](https://github.com/Aure33/InazumaEleven-Archipelago) and
[Inazuma Eleven 2](https://github.com/Aure33/InazumaEleven2-Archipelago) worlds: same engine, same file formats, same
method.

Work is tracked on the [project board](https://github.com/users/Aure33/projects/5). Each phase below is a
[milestone](https://github.com/Aure33/InazumaEleven3-Archipelago/milestones), and it ends with a result that can be
tested, not with a date.

## Scope of v1.0

Not decided yet. The feasibility study (milestone M1) proposes it and the owner validates it. The aim is **the same
features as the first two worlds**: chests, story matches, chapter ends and story gifts as locations; key items as
progression; goals (end of the story, a chosen chapter, post-game routes); Progressive Chapters, friendly matches and
grades, challenge wins, recruits, shop checks, experience multiplier, DeathLink; chests and shops that name the
Archipelago item; a `.apie3` launch file; a PopTracker pack.

Open questions for M1: does BizHawk's 3DS core run the game with readable, stable memory and a working Lua remote
(#18), and how is the Level-5 `archive_op.fa` read (#4)? *Lightning Bolt* and *Bomb Blast* may be added later.

## Milestones

| # | Milestone | Done when |
|---|---|---|
| M0 | Project setup | Board, labels, milestones, templates, ROADMAP, CONTRIBUTING, CI and research tools exist, and CI is green on `main` |
| M1 | ROM data and feasibility | The 3DS platform check is done (#18); a script reads items, chests, matches, milestones, teams, maps and techniques from the 3DS ROM and writes their names to `research/rom_names.md`; the feasibility study is validated |
| M2 | Memory map | `research/ram_map.md` lists the chest flags, story flag, inventory, received-items counter, player position, scene state and match state, each verified in game in English and French |
| M3 | Minimal world (v0.1.0) | A chapter 1 world generates and its tests pass in CI |
| M4 | Minimal client (v0.1.0) | In a live test (English and French) the client sends a check, receives an item, takes back the original item and resends offline checks without duplicates; the `.apie3` file starts BizHawk and the client |
| M5 | Full story (v0.1.0) | All chapters are in the world with per-location logic, the goal is the end of the story, and mass seed generation passes |
| M6 | PopTracker pack | A pack with the same logic as the world, with pins on the minimaps, shows correct locations on a real seed |
| M7 | Options | Each chosen option is in the world, tested in game and documented |
| M8 | First multiworld (v1.0.0) | A full multiworld with other players is finished without blocking, and v1.0.0 is released |

## Versions

- `0.x` until the first multiworld game, then `1.0.0`. The version is `world_version` in
  `worlds/inazuma_eleven_3/archipelago.json`.
- Each merge to `main` rebuilds the **`dev` pre-release**, which is for testing.
- Stable versions are published by pushing a tag `vX.Y.Z` (see [CONTRIBUTING.md](CONTRIBUTING.md#releases)).
