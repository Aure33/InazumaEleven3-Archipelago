import os
from typing import Any, ClassVar

from BaseClasses import Tutorial
from worlds.AutoWorld import WebWorld, World
from worlds.LauncherComponents import Component, Type, components

from . import client as client  # importing the module registers the BizHawk client
from . import chapters, items, locations, regions, rules
from .options import InazumaEleven3Options
from .rom import InazumaEleven3ProcedurePatch, InazumaEleven3Settings


def launch_minimap_tool() -> None:
    from .minimap_tool import launch
    launch()


components.append(Component(
    "Inazuma Eleven 3 PopTracker maps", func=launch_minimap_tool, component_type=Type.TOOL,
    description="Adds the game's maps to the PopTracker pack, from your own ROM."))


class InazumaEleven3WebWorld(WebWorld):
    game = items.GAME_NAME
    theme = "grass"
    tutorials = [
        Tutorial(
            "Multiworld Setup Guide",
            "A guide to setting up Inazuma Eleven 3 for Archipelago.",
            "English",
            "setup_en.md",
            "setup/en",
            ["Aure33"],
        ),
    ]


class InazumaEleven3World(World):
    """
    Inazuma Eleven 3 is a football RPG for the Nintendo 3DS (European releases Lightning Bolt, Bomb Blast and Team Ogre
    Attacks!). Mark Evans and Inazuma Japan take on the Football Frontier International, from the Asian preliminaries
    to the world finals on Liocott Island.
    """

    game = items.GAME_NAME
    web = InazumaEleven3WebWorld()
    options_dataclass = InazumaEleven3Options
    options: InazumaEleven3Options
    settings_key = "inazuma_eleven_3_settings"
    settings: ClassVar[InazumaEleven3Settings]

    item_name_to_id = items.ITEM_NAME_TO_ID
    location_name_to_id = locations.LOCATION_NAME_TO_ID
    item_name_groups = items.ITEM_NAME_GROUPS
    location_name_groups = locations.LOCATION_NAME_GROUPS

    @property
    def last_chapter(self) -> int:
        """The last chapter with locations: Goal Chapter, or the whole story when the goal comes after it."""
        return locations.LAST_CHAPTER if self.options.goal else self.options.goal_chapter.value

    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)

    def set_rules(self) -> None:
        rules.set_all_rules(self)

    def create_items(self) -> None:
        goal = self.last_chapter
        captains = bool(self.options.captain_chests)
        contents = locations.original_contents(goal, captains)
        # Keys needed by the included chests but not found in them (bought in shops in the game).
        for data in locations.included_chests(goal, captains):
            for key in data.keys:
                if key not in contents:
                    contents.append(key)
        # Same for the region maps, which open shops and captains too: one of those that open the place is enough.
        for region_maps in locations.region_maps_needed(self):
            if not set(region_maps) & set(contents):
                contents.append(region_maps[0])
        if self.options.progressive_chapters:
            contents += [items.PROGRESSIVE_CHAPTER] * chapters.items_needed(goal)
        items.create_all_items(self, contents)

    def create_item(self, name: str) -> items.InazumaEleven3Item:
        return items.create_item(self, name)

    def get_filler_item_name(self) -> str:
        return items.FILLER_ITEM

    def generate_output(self, output_directory: str) -> None:
        # The patch holds no change to the game: opening it starts BizHawk with the ROM and the BizHawk Client.
        patch = InazumaEleven3ProcedurePatch(player=self.player, player_name=self.player_name)
        patch.write(os.path.join(output_directory,
                                 f"{self.multiworld.get_out_file_name_base(self.player)}{patch.patch_file_ending}"))

    def fill_slot_data(self) -> dict[str, Any]:
        goal = self.last_chapter
        # The client sends the goal when the story step reaches goal_story_step, or, with the goal "team_ogre", when the
        # game marks Team Ogre as beaten (ram.py).
        return {"goal": self.options.goal.value, "goal_chapter": goal, "goal_story_step": locations.chapter_end_step(goal),
                # The client holds each new chapter until its Progressive Chapter item is received (chapters.py).
                "progressive_chapters": self.options.progressive_chapters.value,
                "captain_chests": self.options.captain_chests.value,
                "exp_multiplier": self.options.exp_multiplier.value,
                "shop_checks": self.options.shop_checks.value,
                "friendly_matches": self.options.friendly_matches.value,
                "friendly_match_grades": (self.options.friendly_match_grades.value
                                          if self.options.friendly_matches else 0),
                "friendly_match_extra_teams": int(bool(self.options.friendly_matches)
                                                  and bool(self.options.friendly_match_extra_teams)),
                "challenge_wins": len(locations.included_challenges(goal, self.options.challenge_wins.value)),
                "recruits": len(locations.included_recruits(goal, self.options.recruits.value)),
                "special_recruits": self.options.special_recruits.value,
                "death_link": self.options.death_link.value,
                "death_link_penalty": self.options.death_link_penalty.value}
