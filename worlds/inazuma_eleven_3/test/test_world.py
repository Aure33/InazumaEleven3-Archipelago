from collections import Counter

from ..items import ITEM_NAME_TO_ID, PROGRESSION_ITEMS, PROGRESSIVE_CHAPTER
from ..location_data import CHESTS, ITEMS, POINTS, STORY_GIFTS, STORY_MATCHES
from ..locations import (LOCATION_NAME_TO_ID, included_challenges, included_chapter_ends, included_chests,
                         included_friendlies, included_gifts, included_matches, included_recruits, included_shop_goods,
                         included_special_recruits, original_contents)
from ..regions import chapter_region
from . import InazumaEleven3TestBase


class WorldContents:
    """Checks shared by the goal chapters (mixed into a test base)."""

    def check_locations_and_pool(self) -> None:
        goal = self.world.last_chapter
        names = {location.name for location in self.multiworld.get_locations(self.player) if location.address}
        captains = bool(self.world.options.captain_chests)
        expected = ({data.name for data in included_chests(goal, captains)} | {data.name for data in included_matches(goal)}
                    | {f"Chapter {chapter} Complete" for chapter in included_chapter_ends(goal, bool(self.world.options.goal))}
                    | {data.name for data in included_gifts(goal)})
        expected |= set(included_shop_goods(goal, self.world.options.shop_checks.value))
        expected |= set(included_friendlies(goal, bool(self.world.options.friendly_matches),
                                            self.world.options.friendly_match_grades.value,
                                            bool(self.world.options.friendly_match_extra_teams)))
        expected |= set(included_challenges(goal, self.world.options.challenge_wins.value))
        expected |= set(included_recruits(goal, self.world.options.recruits.value))
        expected |= set(included_special_recruits(goal, bool(self.world.options.special_recruits)))
        self.assertEqual(expected, names)
        pool = Counter(item.name for item in self.multiworld.itempool if item.player == self.player)
        self.assertEqual(len(names), sum(pool.values()))
        self.assertGreaterEqual(pool, Counter(original_contents(goal, captains)))
        for data in included_chests(goal, captains):
            for name in data.captain_maps or ():
                self.assertGreaterEqual(pool[name], 1, data)
            for key in data.keys:
                self.assertGreaterEqual(pool[key], 1, key)
            if data.region_maps:
                self.assertTrue(any(pool[name] for name in data.region_maps), data)


class TestWholeStory(WorldContents, InazumaEleven3TestBase):
    def test_contents(self) -> None:
        self.check_locations_and_pool()


class TestChapterOne(WorldContents, InazumaEleven3TestBase):
    options = {"goal_chapter": 1}

    def test_contents(self) -> None:
        self.check_locations_and_pool()
        self.assertTrue(all(data.chapter == 1 for data in included_chests(1)))


class TestData(InazumaEleven3TestBase):
    run_default_tests = False

    def test_ids_are_unique(self) -> None:
        self.assertEqual(len(ITEM_NAME_TO_ID), len(set(ITEM_NAME_TO_ID.values())))
        self.assertEqual(len(LOCATION_NAME_TO_ID), len(set(LOCATION_NAME_TO_ID.values())))

    def test_chest_contents_are_items(self) -> None:
        for data in CHESTS:
            self.assertIn(data.contents[0], ITEM_NAME_TO_ID, data)
            for name in (*data.keys, *data.region_maps):
                self.assertIn(name, PROGRESSION_ITEMS, data)

    def test_points_and_matches(self) -> None:
        self.assertTrue(all(name in ITEM_NAME_TO_ID for name in POINTS))
        self.assertTrue(all(1 <= data.chapter <= 10 for data in STORY_MATCHES))
        self.assertTrue(all(kind for _, kind in ITEMS.values()))

    def test_story_gifts(self) -> None:
        self.assertEqual(len(STORY_GIFTS), len({data.name for data in STORY_GIFTS}))
        numbers = {number for number, _ in ITEMS.values()}
        for data in STORY_GIFTS:
            self.assertTrue(1 <= data.chapter <= 10, data)
            self.assertEqual(data.chapter, min(10, data.story_step // 10_000 - (data.story_step % 10_000 == 0)), data)
            if data.shuffled:
                self.assertTrue(set(data.items) <= numbers, data)
        self.assertIn("Big Bang", original_contents(10))
        self.assertNotIn("Big Bang", original_contents(9))


class TestProgressiveChapters(WorldContents, InazumaEleven3TestBase):
    options = {"progressive_chapters": True}

    def test_contents(self) -> None:
        self.check_locations_and_pool()
        self.assertEqual(9, sum(item.name == PROGRESSIVE_CHAPTER for item in self.multiworld.itempool))

    def test_chapters_wait_for_the_item(self) -> None:
        second, third = self.world.get_location("Chapter 2 Complete"), self.world.get_location("Chapter 3 Complete")
        items = self.get_items_by_name(PROGRESSIVE_CHAPTER)
        self.assertFalse(second.can_reach(self.multiworld.state))
        self.collect(items[0])
        self.assertTrue(second.can_reach(self.multiworld.state))
        self.assertFalse(third.can_reach(self.multiworld.state))
        self.collect(items[1])
        self.assertTrue(third.can_reach(self.multiworld.state))
        fourth = self.world.get_location("Chapter 4 Complete")
        self.assertFalse(fourth.can_reach(self.multiworld.state))
        self.collect(items[2])
        self.assertTrue(fourth.can_reach(self.multiworld.state))
        fifth = self.world.get_location("Chapter 5 Complete")
        self.assertFalse(fifth.can_reach(self.multiworld.state))
        self.collect(items[3])
        self.assertTrue(fifth.can_reach(self.multiworld.state))
        sixth = self.world.get_location("Chapter 6 Complete")
        self.assertFalse(sixth.can_reach(self.multiworld.state))
        self.collect(items[4])
        self.assertTrue(sixth.can_reach(self.multiworld.state))
        seventh = self.world.get_location("Chapter 7 Complete")
        self.assertFalse(seventh.can_reach(self.multiworld.state))
        self.collect(items[5])
        self.assertTrue(seventh.can_reach(self.multiworld.state))
        eighth = self.world.get_location("Chapter 8 Complete")
        self.assertFalse(eighth.can_reach(self.multiworld.state))
        self.collect(items[6])
        self.assertTrue(eighth.can_reach(self.multiworld.state))
        ninth = self.world.get_location("Chapter 9 Complete")
        self.assertFalse(ninth.can_reach(self.multiworld.state))
        self.collect(items[7])
        self.assertTrue(ninth.can_reach(self.multiworld.state))
        tenth = self.world.get_region(chapter_region(10))
        self.assertFalse(tenth.can_reach(self.multiworld.state))
        self.collect(items[8])
        self.assertTrue(tenth.can_reach(self.multiworld.state))


class TestProgressiveChaptersChapterOne(WorldContents, InazumaEleven3TestBase):
    options = {"progressive_chapters": True, "goal_chapter": 1}

    def test_contents(self) -> None:
        self.check_locations_and_pool()
        self.assertFalse(self.get_items_by_name(PROGRESSIVE_CHAPTER))


class TestWithoutProgressiveChapters(WorldContents, InazumaEleven3TestBase):
    options = {"progressive_chapters": False}

    def test_contents(self) -> None:
        self.check_locations_and_pool()
        self.assertFalse(self.get_items_by_name(PROGRESSIVE_CHAPTER))


class TestGoalTeamOgre(WorldContents, InazumaEleven3TestBase):
    options = {"goal": "team_ogre", "goal_chapter": 3}

    def test_contents(self) -> None:
        self.check_locations_and_pool()  # the whole story, whatever Goal Chapter says
        names = {location.name for location in self.multiworld.get_locations(self.player)}
        self.assertIn("Chapter 10 Complete", names)
        slot_data = self.world.fill_slot_data()
        self.assertEqual((1, 10), (slot_data["goal"], slot_data["goal_chapter"]))


class TestShopChecks(WorldContents, InazumaEleven3TestBase):
    options = {"shop_checks": 8}

    def test_contents(self) -> None:
        self.check_locations_and_pool()

    def test_shop_locations(self) -> None:
        names = {location.name for location in self.multiworld.get_locations(self.player)}
        self.assertIn("G-Mart - Inazuma - Buy Milk", names)
        for name in included_shop_goods(10, 8):
            self.assertFalse(self.world.get_location(name).item_rule(self.world.create_item("Map of Nara")))
