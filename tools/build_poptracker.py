"""Build the PopTracker pack of the world from its own data, so the two never diverge (issue #15).

The pack has one tab per area with a card per room: its minimap from the game (top screen) with a pin on each chest,
where it stands (tools/poptracker_pins.json, made from the ROM by `research/scripts/minimaps.py pins`), a Story tab with
the story matches and the end of each chapter, a Shops tab with a card per shop, one tab per other option, and the
progression items (door keys and region maps). The minimaps come from the ROM: extract them first (they stay in
build/, out of Git), or the cards get a grey box:
    research/.venv/bin/python research/scripts/minimaps.py render build/tracker_assets/minimaps

Logic: the same as rules.py, location by location (door keys, region maps), plus the story chapter the player has
reached (the client stores it in the server's data storage, client.tracker_keys; with progressive_chapters, never beyond
the Progressive Chapter items received, so the counter of those items is only shown). Autotracking uses the Archipelago
connection of PopTracker: received items and checked locations come from the server, slot_data gives the goal chapter
(later locations are hidden) and shop_checks (the goods that are not locations are hidden).

Run with the Python of the Archipelago clone (it imports the world):
    ~/Coding/ArchipelagoRom/Archipelago/.venv/bin/python tools/build_poptracker.py [--deploy <PopTracker packs folder>]
Output: build/poptracker/inazuma_eleven_3/ and build/poptracker/inazuma_eleven_3.zip. Without the minimaps the
pack still works, with grey boxes (that is the one CI builds); with --require-minimaps the build fails instead.
tools/release_pack.sh publishes the complete pack on a release.
"""
from __future__ import annotations

import itertools
import json
import math
import os
import shutil
import sys
from collections import defaultdict
from pathlib import Path
from typing import NamedTuple

REPO = Path(__file__).resolve().parent.parent
ARCHIPELAGO = Path(os.environ.get("ARCHIPELAGO", Path.home() / "Coding/ArchipelagoRom/Archipelago"))
sys.path.insert(0, str(ARCHIPELAGO))

from PIL import Image, ImageDraw, ImageFont

from worlds.inazuma_eleven_3.chapters import items_needed
from worlds.inazuma_eleven_3.client import tracker_keys
from worlds.inazuma_eleven_3.items import GAME_NAME, ITEM_NAME_TO_ID, PROGRESSION_ITEMS, PROGRESSIVE_CHAPTER
from worlds.inazuma_eleven_3.location_data import CHESTS, SHOPS, STORY_GIFTS, STORY_MATCHES, ChestData
from worlds.inazuma_eleven_3.locations import (
    CHALLENGE_CHAPTER,
    CHALLENGES,
    FRIENDLY_CHECKS,
    FRIENDLY_GRADES,
    FRIENDLY_IDS,
    FRIENDLY_TEAMS,
    LAST_CHAPTER,
    LOCATION_NAME_TO_ID,
    RECRUIT_TIERS,
    RECRUITS,
    SHOP_GOODS,
    SPECIAL_RECRUITS,
    chapter_name,
)
from worlds.inazuma_eleven_3.options import ShopChecks

OUT = REPO / "build/poptracker/inazuma_eleven_3"
MINIMAPS = REPO / "build/tracker_assets/minimaps"
PINS = json.loads((REPO / "tools/poptracker_pins.json").read_text())
"""Per map: the useful frame of its minimap (pixels); per chest and map: its pixel on that minimap (research C89)."""
VERSION = json.loads((REPO / "worlds/inazuma_eleven_3/archipelago.json").read_text())["world_version"]
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
BACKGROUND, GOLD, WHITE = (24, 24, 30), (245, 215, 120), (235, 235, 235)

# Door keys and region maps (progression, rules.py): PopTracker code, colour of the generated icon, short label.
KEYS = {"Club room key": ("clubroom", (150, 100, 60), "CR"), "Gym key": ("gym", (230, 140, 40), "GY"),
        "Sweet shop key": ("sweetshop", (220, 100, 160), "SS"), "Laboratory key": ("laboratory", (60, 140, 220), "LB"),
        "Map of Nara": ("nara", (120, 190, 60), "Na"), "Map of Osaka": ("osaka", (200, 70, 60), "Os"),
        "Map of Naniwa Land": ("naniwa", (170, 80, 190), "NL"), "Map of Fukuoka": ("fukuoka", (60, 180, 170), "Fu"),
        "Map of Okinawa": ("okinawa", (230, 200, 60), "Ok")}
assert set(KEYS) == PROGRESSION_ITEMS, "every progression item of the world needs an icon here"
MAPS = tuple(name for name in KEYS if name.startswith("Map of"))

# One tab per area, chosen by the start of the map code (the same prefixes open the tab when following the player).
BOARDS = (("Inazuma Town", ("mr01", "mr02")), ("Raimon and Schools", ("mr03", "mr07", "mr08", "mr19")),
          ("Japan", ("mr09", "mr10", "mr11", "mr12", "mr13", "mr14", "mr15")), ("Tokyo", ("mr20",)),
          ("Liocott", ("mr21", "mr22", "mr23", "mr24", "mr25", "mr26", "mr27", "mr28")),
          ("Stadium Ports", ("mr29", "mr30", "mr31", "mr32", "mr33")), ("Other", ("mr88",)))
COLUMNS, CARD_W, TITLE_H, GAP, PIN, PINS_PER_ROW, ROW_H = 3, 360, 30, 14, 20, 12, 28
ROOM_COLUMNS, THUMB_W, THUMB_H = 4, 340, 260
STORY_COLUMNS, STORY_W, STORY_H = 2, 420, 218
SHOP_COLUMNS = 4


def font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    try:
        return ImageFont.truetype(FONT, size)
    except OSError:
        return ImageFont.load_default()


def place_of(data: ChestData) -> str:
    return data.name.split(" - ", 1)[0]


def thumbnail(map_code: str) -> tuple[Image.Image, tuple[int, int], float]:
    """The room's minimap cut to its useful frame and scaled to fit the card (a grey box of the same size without the
    extracted images), with the frame's corner and the scale, to put the pins on it."""
    left, top, right, bottom = PINS["maps"][map_code]
    scale = min(THUMB_W / (right - left), THUMB_H / (bottom - top), 2)
    size = (max(1, round((right - left) * scale)), max(1, round((bottom - top) * scale)))
    path = MINIMAPS / f"{map_code}.png"
    if path.exists():
        image = Image.open(path).convert("RGB").crop((left, top, right, bottom))
        image = image.resize(size, Image.NEAREST if scale >= 1 else Image.LANCZOS)
    else:
        image = Image.new("RGB", size, (60, 60, 70))
        draw = ImageDraw.Draw(image)
        for i, line in enumerate(("Map not included", "(game image)")):
            draw.text((size[0] // 2, size[1] // 2 + (i * 2 - 1) * 9), line, font=font(13), fill=WHITE, anchor="mm")
    return image, (left, top), scale


def spread(points: dict[str, tuple[float, float]], bounds: tuple[int, int, int, int]) -> dict[str, tuple[int, int]]:
    """Push apart the pins of chests that stand side by side, so each one can be clicked; keep them in the card."""
    spots = {name: [x, y] for name, (x, y) in points.items()}
    for _ in range(60):
        moved = False
        for a, b in itertools.combinations(sorted(spots), 2):
            (ax, ay), (bx, by) = spots[a], spots[b]
            dx, dy = bx - ax, by - ay
            distance = math.hypot(dx, dy)
            if distance < PIN + 2:
                if distance < 0.01:
                    dx, dy, distance = 1.0, 0.0, 1.0
                push = (PIN + 2 - distance) / 2
                spots[a] = [ax - dx / distance * push, ay - dy / distance * push]
                spots[b] = [bx + dx / distance * push, by + dy / distance * push]
                moved = True
        for spot in spots.values():
            spot[0] = min(max(spot[0], bounds[0] + PIN / 2), bounds[2] - PIN / 2)
            spot[1] = min(max(spot[1], bounds[1] + PIN / 2), bounds[3] - PIN / 2)
        if not moved:
            break
    return {name: (round(x), round(y)) for name, (x, y) in spots.items()}


def board_of(map_code: str) -> str:
    return next(title for title, prefixes in BOARDS if map_code.startswith(prefixes))


def map_id(title: str) -> str:
    return title.lower().replace(" ", "_")


def pin_spot(x: int, y: int, index: int) -> tuple[int, int]:
    return x + 14 + (index % PINS_PER_ROW) * (PIN + 8), y + TITLE_H + 6 + PIN // 2 + (index // PINS_PER_ROW) * ROW_H


class Pin(NamedTuple):
    """One location on a card: a chest of a room, or a good of a shop."""
    name: str
    chapter: int
    order: int


def build_board(rooms: dict[str, list[Pin]], titles: dict[str, str],
                max_columns: int = COLUMNS) -> tuple[Image.Image, dict[str, tuple[int, int]]]:
    """A card per room in columns (each card goes to the shortest column), and the pin spot of every location."""
    cards = []
    for key, pins in sorted(rooms.items(), key=lambda item: (min(d.chapter for d in item[1]), item[0])):
        rows = -(-len(pins) // PINS_PER_ROW)
        cards.append((key, sorted(pins, key=lambda d: d.order), TITLE_H + rows * ROW_H + 14))
    columns = min(max_columns, len(cards))
    heights = [GAP] * columns
    placed = []
    for card in cards:
        column = heights.index(min(heights))
        placed.append((card, GAP + column * (CARD_W + GAP), heights[column]))
        heights[column] += card[2] + GAP
    canvas = Image.new("RGB", (GAP + columns * (CARD_W + GAP), max(heights)), BACKGROUND)
    draw = ImageDraw.Draw(canvas)
    spots: dict[str, tuple[int, int]] = {}
    for (key, pins, height), x, y in placed:
        draw.rounded_rectangle((x, y, x + CARD_W, y + height), radius=8, outline=(90, 90, 110), width=2)
        draw.text((x + 10, y + 7), titles[key], font=font(15), fill=GOLD)
        draw.text((x + CARD_W - 10, y + 8), f"Ch. {min(d.chapter for d in pins)}", font=font(13), fill=WHITE,
                  anchor="ra")
        for index, data in enumerate(pins):
            spots[data.name] = pin_spot(x, y, index)
    return canvas, spots


SLOTS: list[dict] = []
"""Where each minimap goes on a board (written to images/maps/minimap_slots.json): the tool of the apworld
(worlds/inazuma_eleven_3/minimap_tool.py) pastes the player's own minimaps there."""


def build_room_board(title: str, rooms: dict[str, list[ChestData]]) -> tuple[Image.Image, dict[str, tuple[int, int]]]:
    """Cards of the rooms in columns (each card goes to the shortest column), and the pin spot of every chest."""
    cards = []
    for map_code, chests in sorted(rooms.items(), key=lambda item: (min(d.chapter for d in item[1]), item[0])):
        thumb, corner, scale = thumbnail(map_code)
        cards.append((map_code, chests, (thumb, corner, scale), TITLE_H + thumb.height + 10))
    columns = min(ROOM_COLUMNS, len(cards))
    heights = [GAP] * columns
    placed = []
    for card in cards:
        column = heights.index(min(heights))
        placed.append((card, GAP + column * (CARD_W + GAP), heights[column]))
        heights[column] += card[3] + GAP
    canvas = Image.new("RGB", (GAP + columns * (CARD_W + GAP), max(heights)), BACKGROUND)
    draw = ImageDraw.Draw(canvas)
    spots: dict[str, tuple[int, int]] = {}
    for (map_code, chests, (thumb, corner, scale), height), x, y in placed:
        draw.rounded_rectangle((x, y, x + CARD_W, y + height), radius=8, outline=(90, 90, 110), width=2)
        chapter = min(d.chapter for d in chests)
        size = 17
        while size > 11 and draw.textlength(place_of(chests[0]), font=font(size)) > CARD_W - 70:
            size -= 1
        draw.text((x + 10, y + 6 + (17 - size) // 2), place_of(chests[0]), font=font(size), fill=GOLD)
        draw.text((x + CARD_W - 10, y + 7), f"Ch. {chapter}", font=font(14), fill=WHITE, anchor="ra")
        left, top = x + (CARD_W - thumb.width) // 2, y + TITLE_H
        canvas.paste(thumb, (left, top))
        SLOTS.append({"board": map_id(title), "minimap": map_code, "crop": PINS["maps"][map_code],
                      "size": list(thumb.size), "at": [left, top], "nearest": scale >= 1})
        points = {}
        for data in chests:
            px, py = PINS["chests"][str(data.number)][map_code]
            points[data.name] = (left + (px - corner[0]) * scale, top + (py - corner[1]) * scale)
        spots.update(spread(points, (x + 2, top, x + CARD_W - 2, top + thumb.height)))
    return canvas, spots


def story_spot(chapter: int, row: int, index: int) -> tuple[int, int]:
    x, y = ((chapter - 1) % STORY_COLUMNS) * STORY_W, ((chapter - 1) // STORY_COLUMNS) * STORY_H
    return x + 130 + index * 36, y + 62 + row * 48


def story_board() -> Image.Image:
    rows = -(-LAST_CHAPTER // STORY_COLUMNS)
    image = Image.new("RGB", (STORY_COLUMNS * STORY_W, rows * STORY_H), BACKGROUND)
    draw = ImageDraw.Draw(image)
    for chapter in range(1, LAST_CHAPTER + 1):
        x, y = ((chapter - 1) % STORY_COLUMNS) * STORY_W, ((chapter - 1) // STORY_COLUMNS) * STORY_H
        draw.rounded_rectangle((x + 6, y + 6, x + STORY_W - 6, y + STORY_H - 6), radius=10, outline=(200, 160, 60),
                               width=3)
        draw.text((x + 18, y + 12), f"Chapter {chapter}", font=font(22), fill=GOLD)
        draw.text((x + 18, y + 52), "Matches", font=font(15), fill=WHITE)
        draw.text((x + 18, y + 100), "Completed", font=font(15), fill=WHITE)
        draw.text((x + 18, y + 148), "Gifts", font=font(15), fill=WHITE)
    return image


def item_icon(colour: tuple[int, int, int], label: str, size: int = 26) -> Image.Image:
    image = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((3, 3, 61, 61), radius=12, fill=colour, outline=(255, 255, 255), width=3)
    draw.text((32, 33), label, font=font(size), fill=(255, 255, 255), anchor="mm")
    return image


def location(name: str, chapter: int, rules: list[list[str]], map_name: str, spot: tuple[int, int],
             goal: int | None = None, shown: tuple[str, ...] = ()) -> dict:
    """`rules`: alternatives (any one opens it), each a list of item codes that are all needed; `goal`: the first goal
    chapter that includes the location (its chapter by default); `shown`: other codes needed to show it."""
    access = [",".join([f"chapter:{chapter}", *codes]) for codes in rules or [[]]]
    return {"name": name, "access_rules": access, "visibility_rules": [",".join([f"goalch:{goal or chapter}", *shown])],
            "sections": [{"name": "Item", "item_count": 1}],
            "map_locations": [{"map": map_name, "x": spot[0], "y": spot[1]}]}


def chest_rules(data: ChestData) -> list[list[str]]:
    """The keys of its door (all of them), the region maps needed to reach the captain who opens the place (all of them) and,
    in a region that a map opens, any one of those maps (rules.py)."""
    keys = [KEYS[key][0] for key in (*data.keys, *(data.captain_maps or ()))]
    if not data.region_maps:
        return [keys]
    return [[*keys, KEYS[region_map][0]] for region_map in data.region_maps]


def build() -> None:
    SLOTS.clear()
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "images/maps").mkdir(parents=True)
    (OUT / "images/items").mkdir(parents=True)

    if not MINIMAPS.is_dir():
        print(f"{MINIMAPS} is missing: the cards get a grey box (run research/scripts/minimaps.py render first).")

    rooms_by_board: dict[str, dict[str, list[ChestData]]] = defaultdict(lambda: defaultdict(list))
    for data in CHESTS:
        rooms_by_board[board_of(data.map)][data.map].append(data)
    maps, locations, mapping = [], [], {}
    for title, _ in BOARDS:
        canvas, spots = build_room_board(title, rooms_by_board[title])
        canvas.save(OUT / f"images/maps/{map_id(title)}.png")
        maps.append({"name": map_id(title), "location_size": PIN, "location_border_thickness": 3,
                     "img": f"images/maps/{map_id(title)}.png"})
        for room in rooms_by_board[title].values():
            for data in room:
                locations.append(location(data.name, data.chapter, chest_rules(data), map_id(title), spots[data.name],
                                          shown=("captainchests:1",) if data.captain_maps is not None else ()))

    (OUT / "images/maps/minimap_slots.json").write_text(json.dumps({"version": 1, "slots": SLOTS}), encoding="utf-8")
    story_board().save(OUT / "images/maps/story.png")
    maps.append({"name": "story", "location_size": 28, "location_border_thickness": 3, "img": "images/maps/story.png"})
    matches: dict[int, list[str]] = defaultdict(list)
    for match in sorted(STORY_MATCHES, key=lambda m: m.story_step):
        matches[match.chapter].append(match.name)
    for chapter, names in matches.items():
        for index, name in enumerate(names):
            locations.append(location(name, chapter, [[]], "story", story_spot(chapter, 0, index)))
    for chapter in range(1, LAST_CHAPTER + 1):  # a chapter's end is a location only when the goal comes after it
        locations.append(location(chapter_name(chapter), chapter, [[]], "story", story_spot(chapter, 1, 0),
                                  goal=chapter + 1))
    gifts: dict[int, list[str]] = defaultdict(list)
    for gift in STORY_GIFTS:
        gifts[gift.chapter].append(gift.name)
    for chapter, names in gifts.items():
        for index, name in enumerate(names):
            locations.append(location(name, chapter, [[]], "story", story_spot(chapter, 2, index)))
    shops = {shop.number: shop for shop in SHOPS}
    goods: dict[str, list[Pin]] = defaultdict(list)
    for name, good in SHOP_GOODS.items():
        goods[f"{good.shop:03d}"].append(Pin(name, good.chapter, good.rank))
    canvas, spots = build_board(goods, {f"{number:03d}": shop.name for number, shop in shops.items() if shop.goods},
                                SHOP_COLUMNS)
    canvas.save(OUT / "images/maps/shops.png")
    maps.append({"name": "shops", "location_size": PIN, "location_border_thickness": 3, "img": "images/maps/shops.png"})
    for name, good in SHOP_GOODS.items():
        rules = [[KEYS[region_map][0]] for region_map in good.region_maps]
        locations.append(location(name, good.chapter, rules, "shops", spots[name],
                                  shown=(f"shopn:{good.rank + 1}",)))
    # Friendly matches: a card per team, a pin per grade; "friendlyn" is 0 without the option, else 1 + the grades option.
    grade_rank = {grade: rank for rank, (_, grade, _) in enumerate(FRIENDLY_GRADES)}
    cards_of = {f"{team.route}{team.place:02d}": name for name, team in FRIENDLY_TEAMS.items()}
    teams: dict[str, list[Pin]] = defaultdict(list)
    for name, check in FRIENDLY_CHECKS.items():
        teams[f"{check.team.route}{check.team.place:02d}"].append(Pin(name, check.team.chapter, grade_rank[check.grade]))
    canvas, spots = build_board(teams, cards_of)
    canvas.save(OUT / "images/maps/friendly.png")
    maps.append({"name": "friendly", "location_size": PIN, "location_border_thickness": 3,
                 "img": "images/maps/friendly.png"})
    for name, check in FRIENDLY_CHECKS.items():
        extra = ("extrateams:1",) if check.team.route else ()
        locations.append(location(name, check.team.chapter,
                                  [[KEYS[check.team.region_map][0]] if check.team.region_map else []], "friendly",
                                  spots[name], shown=(f"friendlyn:{grade_rank[check.grade] + 1}", *extra)))
    # Challenge wins tiers: one card, a pin per tier; "challengen" is the number of tiers in the slot.
    tiers = {"00": [Pin(name, CHALLENGE_CHAPTER, rank) for rank, name in enumerate(CHALLENGES)]}
    canvas, spots = build_board(tiers, {"00": f"Challenges won, 1 to {max(CHALLENGES.values())}"})
    canvas.save(OUT / "images/maps/challenges.png")
    maps.append({"name": "challenges", "location_size": PIN, "location_border_thickness": 3,
                 "img": "images/maps/challenges.png"})
    for rank, name in enumerate(CHALLENGES):
        locations.append(location(name, CHALLENGE_CHAPTER, [[]], "challenges", spots[name],
                                  shown=(f"challengen:{rank + 1}",)))
    # Recruit tiers: a card per chapter; "recruitn" is the number of tiers in the slot.
    cards: dict[str, list[Pin]] = {}
    for rank, (name, players) in enumerate(RECRUITS.items()):
        cards.setdefault(f"{RECRUIT_TIERS[players]:02}", []).append(Pin(name, RECRUIT_TIERS[players], rank))
    for rank, (name, data) in enumerate(SPECIAL_RECRUITS.items(), start=len(RECRUITS)):
        cards.setdefault("special", []).append(Pin(name, data.chapter, rank))
    titles = {card: "Captains" if card == "special" else "Recruits: " + " / ".join(str(RECRUITS.get(pin.name)) for pin in pins) for card, pins in cards.items()}
    canvas, spots = build_board(cards, titles)
    canvas.save(OUT / "images/maps/recruits.png")
    maps.append({"name": "recruits", "location_size": PIN, "location_border_thickness": 3,
                 "img": "images/maps/recruits.png"})
    for rank, (name, players) in enumerate(RECRUITS.items()):
        locations.append(location(name, RECRUIT_TIERS[players], [[]], "recruits", spots[name],
                                  shown=(f"recruitn:{rank + 1}",)))
    for name, data in SPECIAL_RECRUITS.items():
        locations.append(location(name, data.chapter, [[]], "recruits", spots[name], shown=("captains:1",)))
    for entry in locations:
        mapping[LOCATION_NAME_TO_ID[entry["name"]]] = f"@{entry['name']}/Item"
    expected = {LOCATION_NAME_TO_ID[data.name] for data in CHESTS}
    expected |= {LOCATION_NAME_TO_ID[m.name] for m in STORY_MATCHES}
    expected |= {LOCATION_NAME_TO_ID[chapter_name(c)] for c in range(1, LAST_CHAPTER + 1)}
    expected |= {LOCATION_NAME_TO_ID[gift.name] for gift in STORY_GIFTS}
    expected |= {LOCATION_NAME_TO_ID[name] for name in SHOP_GOODS}
    expected |= set(FRIENDLY_IDS.values())
    expected |= {LOCATION_NAME_TO_ID[name] for name in [*CHALLENGES, *RECRUITS, *SPECIAL_RECRUITS]}
    assert set(mapping) == expected, "every location of the world must be in the pack"

    for name, (code, colour, label) in KEYS.items():
        item_icon(colour, label).save(OUT / f"images/items/{code}.png")
    item_icon((200, 160, 60), "Ch", 24).save(OUT / "images/items/chapter.png")
    item_icon((70, 150, 110), "+Ch", 22).save(OUT / "images/items/progchapter.png")
    item_icon((60, 130, 90), "Sh", 24).save(OUT / "images/items/shopchecks.png")
    item_icon((130, 90, 50), "CC", 24).save(OUT / "images/items/captainchests.png")
    item_icon((60, 90, 170), "Fr", 24).save(OUT / "images/items/friendly.png")
    item_icon((40, 60, 120), "Fr+", 22).save(OUT / "images/items/extrateams.png")
    item_icon((170, 80, 50), "Wi", 24).save(OUT / "images/items/challenges.png")
    item_icon((110, 60, 130), "Re", 24).save(OUT / "images/items/recruits.png")
    item_icon((150, 50, 90), "Ca", 24).save(OUT / "images/items/captains.png")
    item_icon((90, 90, 100), "Map", 20).save(OUT / "images/items/followmap.png")
    Image.new("RGBA", (8, 8), (0, 0, 0, 0)).save(OUT / "images/items/switch.png")
    # A one-stage progressive item that loops: a left click turns the key on and off (a toggle only turns off with a
    # right click), and the autotracking still sets it with .Active.
    items = [{"name": name, "type": "progressive", "codes": code, "allow_disabled": True, "loop": True,
              "stages": [{"name": name, "codes": code, "img": f"images/items/{code}.png"}]}
             for name, (code, _, _) in KEYS.items()]
    items += [
        {"name": "Story chapter reached", "type": "consumable", "codes": "chapter", "img": "images/items/chapter.png",
         "min_quantity": 1, "max_quantity": LAST_CHAPTER, "initial_quantity": 1},
        {"name": f"{PROGRESSIVE_CHAPTER} items received (option progressive_chapters)", "type": "consumable",
         "codes": "progchapter", "img": "images/items/progchapter.png", "max_quantity": items_needed(LAST_CHAPTER),
         "initial_quantity": 0},
        {"name": "Goal chapter (11: Team Ogre, after the story)", "type": "consumable", "codes": "goalch", "img": "images/items/switch.png",
         "max_quantity": LAST_CHAPTER + 1, "initial_quantity": LAST_CHAPTER},
        {"name": "Shop checks per shop (option shop_checks)", "type": "consumable", "codes": "shopn",
         "img": "images/items/shopchecks.png", "max_quantity": ShopChecks.range_end, "initial_quantity": 0},
        {"name": "Chests behind a captain (option captain_chests)", "type": "consumable", "codes": "captainchests",
         "img": "images/items/captainchests.png", "max_quantity": 1, "initial_quantity": 0},
        {"name": "Friendly matches (0 off, 1 wins, 2 grade A, 3 grade S)", "type": "consumable", "codes": "friendlyn",
         "img": "images/items/friendly.png", "max_quantity": len(FRIENDLY_GRADES), "initial_quantity": 0},
        {"name": "Extra teams (option friendly_match_extra_teams)", "type": "consumable", "codes": "extrateams",
         "img": "images/items/extrateams.png", "max_quantity": 1, "initial_quantity": 0},
        {"name": "Challenge wins tiers (option challenge_wins)", "type": "consumable", "codes": "challengen",
         "img": "images/items/challenges.png", "max_quantity": len(CHALLENGES), "initial_quantity": 0},
        {"name": "Recruits tiers (option recruits)", "type": "consumable", "codes": "recruitn",
         "img": "images/items/recruits.png", "max_quantity": len(RECRUITS), "initial_quantity": 0},
        {"name": "Captains to recruit (option special_recruits)", "type": "consumable", "codes": "captains",
         "img": "images/items/captains.png", "max_quantity": 1, "initial_quantity": 0},
        {"name": "Map (open the tab of the area you are in)", "type": "toggle", "codes": "followmap",
         "img": "images/items/followmap.png", "initial_active_state": True},
    ]

    tabs = [{"title": "Story", "content": {"type": "map", "maps": ["story"]}}]
    tabs += [{"title": title, "content": {"type": "map", "maps": [map_id(title)]}} for title, _ in BOARDS]
    tabs.append({"title": "Shops", "content": {"type": "map", "maps": ["shops"]}})
    tabs.append({"title": "Friendly", "content": {"type": "map", "maps": ["friendly"]}})
    tabs.append({"title": "Challenges", "content": {"type": "map", "maps": ["challenges"]}})
    tabs.append({"title": "Recruits", "content": {"type": "map", "maps": ["recruits"]}})
    grid = [["chapter", "progchapter", *(code for code, _, _ in KEYS.values()), "shopn", "captainchests", "friendlyn", "extrateams", "challengen", "recruitn",
             "captains", "followmap"]]
    files = {
        "manifest.json": {
            "name": "Inazuma Eleven 3 Archipelago", "game_name": GAME_NAME, "package_uid": "ap_inazuma_eleven_3",
            "package_version": VERSION, "platform": "3ds", "author": "Aure33", "min_poptracker_version": "0.25.4",
            "variants": {"standard": {"display_name": "Map Tracker", "flags": ["ap"]}},
        },
        "items/items.json": items,
        "maps/maps.json": maps,
        "locations/locations.json": locations,
        "layouts/tracker.json": {
            "tracker_default": {"type": "dock", "content": [
                {"type": "itemgrid", "dock": "top", "item_size": 48, "rows": grid},
                {"type": "tabbed", "tabs": tabs},
            ]},
            "tracker_broadcast": {"type": "itemgrid", "item_size": 48, "rows": grid},
        },
    }
    for path, content in files.items():
        (OUT / path).parent.mkdir(parents=True, exist_ok=True)
        (OUT / path).write_text(json.dumps(content, indent=2) + "\n", encoding="utf-8")

    keys = tracker_keys(0, 0)
    item_lines = [f"    [{ITEM_NAME_TO_ID[name]}] = \"{code}\"," for name, (code, _, _) in KEYS.items()]
    location_lines = [f"    [{ap_id}] = {json.dumps(path, ensure_ascii=False)}," for ap_id, path in sorted(mapping.items())]
    tab_lines = [f"    [\"{prefix}\"] = \"{title}\"," for title, prefixes in BOARDS for prefix in prefixes]
    scripts = {
        "scripts/init.lua": """Tracker:AddItems("items/items.json")
Tracker:AddMaps("maps/maps.json")
Tracker:AddLocations("locations/locations.json")
Tracker:AddLayouts("layouts/tracker.json")
ScriptHost:LoadScript("scripts/autotracking.lua")
""",
        "scripts/mapping.lua": "-- Generated by tools/build_poptracker.py: do not edit by hand.\nITEM_MAPPING = {\n"
                              + "\n".join(item_lines) + "\n}\nLOCATION_MAPPING = {\n" + "\n".join(location_lines)
                              + "\n}\nMAP_TABS = {\n" + "\n".join(tab_lines) + "\n}\n"
                              + f"CHAPTER_ITEM_ID = {ITEM_NAME_TO_ID[PROGRESSIVE_CHAPTER]}\n"
                              + f"MAP_KEY_PREFIX = \"{keys['map'][:-len('0_0')]}\"\n"
                              + f"CHAPTER_KEY_PREFIX = \"{keys['chapter'][:-len('0_0')]}\"\n",
        "scripts/autotracking.lua": """ScriptHost:LoadScript("scripts/mapping.lua")

local map_key = nil
local chapter_key = nil

local function set_count(code, count)
    local item = Tracker:FindObjectForCode(code)
    if item then item.AcquiredCount = count end
end

function onClear(slot_data)
    for _, code in pairs(ITEM_MAPPING) do
        local item = Tracker:FindObjectForCode(code)
        if item then item.Active = false end
    end
    for _, path in pairs(LOCATION_MAPPING) do
        local section = Tracker:FindObjectForCode(path)
        if section then section.AvailableChestCount = section.ChestCount end
    end
    if slot_data["goal_chapter"] ~= nil then set_count("goalch", slot_data["goal_chapter"] + (slot_data["goal"] or 0)) end
    set_count("shopn", slot_data["shop_checks"] or 0)
    set_count("captainchests", slot_data["captain_chests"] or 0)
    local friendly = 0
    if (slot_data["friendly_matches"] or 0) ~= 0 then friendly = 1 + (slot_data["friendly_match_grades"] or 0) end
    set_count("friendlyn", friendly)
    set_count("extrateams", slot_data["friendly_match_extra_teams"] or 0)
    set_count("challengen", slot_data["challenge_wins"] or 0)
    set_count("recruitn", slot_data["recruits"] or 0)
    set_count("captains", slot_data["special_recruits"] or 0)
    set_count("chapter", 1)
    set_count("progchapter", 0)
    -- Current map and chapter, stored by the client.
    local suffix = Archipelago.TeamNumber .. "_" .. Archipelago.PlayerNumber
    map_key = MAP_KEY_PREFIX .. suffix
    chapter_key = CHAPTER_KEY_PREFIX .. suffix
    Archipelago:SetNotify({map_key, chapter_key})
    Archipelago:Get({map_key, chapter_key})
end

function onStorage(key, value)
    if key == chapter_key and type(value) == "number" then
        set_count("chapter", value)
    elseif key == map_key and type(value) == "string" then
        local follow = Tracker:FindObjectForCode("followmap")
        if follow and not follow.Active then return end
        local tab = MAP_TABS[string.sub(value, 1, 4)]
        if tab then Tracker:UiHint("ActivateTab", tab) end
    end
end

function onItem(index, item_id, item_name, player_number)
    if item_id == CHAPTER_ITEM_ID then
        local chapters = Tracker:FindObjectForCode("progchapter")
        if chapters then chapters.AcquiredCount = chapters.AcquiredCount + 1 end
        return
    end
    local code = ITEM_MAPPING[item_id]
    if not code then return end
    local item = Tracker:FindObjectForCode(code)
    if item then item.Active = true end
end

function onLocation(location_id, location_name)
    local path = LOCATION_MAPPING[location_id]
    if not path then return end
    local section = Tracker:FindObjectForCode(path)
    if section then section.AvailableChestCount = section.AvailableChestCount - 1 end
end

Archipelago:AddClearHandler("clear handler", onClear)
Archipelago:AddItemHandler("item handler", onItem)
Archipelago:AddLocationHandler("location handler", onLocation)
Archipelago:AddSetReplyHandler("storage handler", function(key, value, old_value) onStorage(key, value) end)
Archipelago:AddRetrievedHandler("storage retrieved handler", onStorage)
""",
    }
    (OUT / "scripts").mkdir()
    for path, content in scripts.items():
        (OUT / path).write_text(content, encoding="utf-8")

    archive = shutil.make_archive(str(OUT), "zip", OUT)
    print(f"Pack: {OUT} ({len(maps)} maps, {len(mapping)} locations); archive: {archive}")


if __name__ == "__main__":
    missing = sorted({data.map for data in CHESTS if not (MINIMAPS / f"{data.map}.png").exists()})
    if "--require-minimaps" in sys.argv[1:] and missing:
        sys.exit(f"Minimaps missing in {MINIMAPS}: {', '.join(missing)}")
    build()
    if "--deploy" in sys.argv[1:]:
        target = Path(sys.argv[sys.argv.index("--deploy") + 1]) / "inazuma_eleven_3"
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(OUT, target)
        print(f"Copied to: {target}")
