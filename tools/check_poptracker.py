"""Check that the built PopTracker pack has the same locations, ids and logic as the world (issue #15).

For each goal chapter (with every shop check, then with none and three), the locations the pack shows are compared with
the world's. Then, for each of the 512 sets of
keys and region maps, the locations the world can reach are compared with the ones the pack shows as available, with
the story chapter set to the goal (PopTracker rules: any rule of the list, each rule a comma-separated list of codes that
are all needed). The same with every key and each number of Progressive Chapter items: the pack is given the chapter the
client sends for it (chapters.reachable_chapter). Also checked: the location ids of scripts/mapping.lua, the item codes, and
that the Progressive Chapter items are counted and shown.
Run after tools/build_poptracker.py, with the Python of the Archipelago clone:
    ~/Coding/ArchipelagoRom/Archipelago/.venv/bin/python tools/check_poptracker.py
"""
from __future__ import annotations

import itertools
import json
import os
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
ARCHIPELAGO = Path(os.environ.get("ARCHIPELAGO", Path.home() / "Coding/ArchipelagoRom/Archipelago"))
PACK = REPO / "build/poptracker/inazuma_eleven_3"
sys.path.insert(0, str(ARCHIPELAGO))
os.chdir(ARCHIPELAGO)

from BaseClasses import CollectionState
from test.general import setup_multiworld

from worlds.inazuma_eleven_3 import InazumaEleven3World
from worlds.inazuma_eleven_3.chapters import items_needed, reachable_chapter
from worlds.inazuma_eleven_3.items import ITEM_NAME_TO_ID, PROGRESSION_ITEMS, PROGRESSIVE_CHAPTER
from worlds.inazuma_eleven_3.locations import LOCATION_NAME_TO_ID
from worlds.inazuma_eleven_3.options import ShopChecks

Counts = dict[str, int]


def rule_met(rule: str, counts: Counts) -> bool:
    for code in filter(None, rule.split(",")):
        name, _, need = code.partition(":")
        if counts.get(name, 0) < int(need or 1):
            return False
    return True


def rules_met(rules: list[str], counts: Counts) -> bool:
    return not rules or any(rule_met(rule, counts) for rule in rules)


def pack_locations() -> dict[str, dict]:
    found: dict[str, dict] = {}

    def walk(entries: list[dict]) -> None:
        for entry in entries:
            if "sections" in entry:
                found[entry["name"]] = entry
            walk(entry.get("children", []))

    walk(json.loads((PACK / "locations/locations.json").read_text()))
    return found


def mappings() -> tuple[dict[int, str], dict[int, str]]:
    lua = (PACK / "scripts/mapping.lua").read_text()
    items_part, locations_part = lua.split("LOCATION_MAPPING", 1)
    items = {int(n): code for n, code in re.findall(r'\[(\d+)\] = "([^"]+)"', items_part)}
    locations = {int(n): path for n, path in re.findall(r'\[(\d+)\] = "@(.+)/[^/"]+"', locations_part)}
    return items, locations


def main() -> int:
    errors: list[str] = []
    locations = pack_locations()
    item_mapping, location_mapping = mappings()
    if set(item_mapping) != {ITEM_NAME_TO_ID[name] for name in PROGRESSION_ITEMS}:
        errors.append(f"ITEM_MAPPING: {sorted(item_mapping)}")
    if f"CHAPTER_ITEM_ID = {ITEM_NAME_TO_ID[PROGRESSIVE_CHAPTER]}\n" not in (PACK / "scripts/mapping.lua").read_text():
        errors.append("CHAPTER_ITEM_ID: not the id of the Progressive Chapter item")
    counter = next((item for item in json.loads((PACK / "items/items.json").read_text())
                    if item["codes"] == "progchapter"), {})
    if counter.get("max_quantity") != items_needed(10):
        errors.append(f"Progressive Chapter counter: {counter}")
    layouts = json.loads((PACK / "layouts/tracker.json").read_text())
    for grid in (layouts["tracker_default"]["content"][0], layouts["tracker_broadcast"]):
        if not any("progchapter" in row for row in grid["rows"]):
            errors.append("Progressive Chapter counter: not in the layout")
    code_of = {name: item_mapping[ITEM_NAME_TO_ID[name]] for name in PROGRESSION_ITEMS}
    for location_id, name in location_mapping.items():
        if LOCATION_NAME_TO_ID.get(name) != location_id:
            errors.append(f"LOCATION_MAPPING: {location_id} -> {name}")
        if name not in locations:
            errors.append(f"not in locations.json: {name}")
    if set(location_mapping.values()) != set(locations):
        errors.append(f"in locations.json, not mapped: {sorted(set(locations) - set(location_mapping.values()))}")

    checked = 0
    for goal in range(1, 12):  # 11: the goal "team_ogre", after the story
        # (shop checks, friendly matches, grades, tiers of challenge wins and of recruits); the last one is kept for the logic below
        for shop_checks, friendly, grades, tiers in ((0, 0, 2, 0), (3, 1, 0, 3), (0, 1, 1, 0),
                                                     (ShopChecks.range_end, 1, 2, 10)):
            multiworld = setup_multiworld(InazumaEleven3World,
                                          options={"goal": int(goal > 10), "goal_chapter": min(goal, 10), "shop_checks": shop_checks,
                                                   "captain_chests": bool(tiers), "friendly_matches": friendly,
                                                   "friendly_match_grades": grades,
                                                   "friendly_match_extra_teams": bool(tiers),
                                                   "challenge_wins": tiers, "recruits": 10 - tiers if goal % 2 else tiers,
                                                   "special_recruits": bool(tiers)})
            world_names = {location.name for location in multiworld.get_locations(1) if location.address is not None}
            base = {"goalch": goal, "chapter": min(goal, 10), "shopn": shop_checks,
                    "captainchests": int(bool(tiers)), "friendlyn": 1 + grades if friendly else 0,
                    "extrateams": int(bool(friendly and tiers)),
                    "challengen": multiworld.worlds[1].fill_slot_data()["challenge_wins"],
                    "recruitn": multiworld.worlds[1].fill_slot_data()["recruits"],
                    "captains": int(bool(tiers))}
            shown = {name for name, entry in locations.items() if rules_met(entry.get("visibility_rules", []), base)}
            if shown != world_names:
                errors.append(f"goal {goal}, shop_checks {shop_checks}, friendly {friendly}/{grades}, "
                              f"challenges {tiers}: shown, not in the world: "
                              f"{sorted(shown - world_names)}; in the world, hidden: {sorted(world_names - shown)}")
        every_chapter = items_needed(goal)
        cases = [(keys, every_chapter) for size in range(len(PROGRESSION_ITEMS) + 1)
                 for keys in itertools.combinations(sorted(PROGRESSION_ITEMS), size)]
        cases += [(tuple(sorted(PROGRESSION_ITEMS)), received) for received in range(every_chapter)]
        for keys, received in cases:
            state = CollectionState(multiworld)
            for name in (*keys, *[PROGRESSIVE_CHAPTER] * received):
                state.collect(multiworld.worlds[1].create_item(name), prevent_sweep=True)
            reached = {location.name for location in multiworld.get_reachable_locations(state, 1)
                       if location.address is not None}
            counts = base | {"chapter": reachable_chapter(min(goal, 10), received)} | {code_of[name]: 1 for name in keys}
            available = {name for name in shown if rules_met(locations[name].get("access_rules", []), counts)}
            if reached != available:
                errors.append(f"goal {goal}, keys {keys}, {received} chapter items: world only {sorted(reached - available)}; "
                              f"pack only {sorted(available - reached)}")
            checked += 1
    for error in errors[:20]:
        print(error)
    print(f"{len(locations)} pack locations, {checked} item sets x goals compared, {len(errors)} difference(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
