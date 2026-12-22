from unittest import TestCase

from ..client import done_locations
from ..locations import LOCATION_NAME_TO_ID, RECRUITS, SPECIAL_RECRUITS, STORY_ROSTER
from ..ram import ROSTER_SIZE
from . import InazumaEleven3TestBase
from .test_client import snapshot
from .test_world import WorldContents


class TestRoster(TestCase):
    def sent(self, records: set[int]) -> list[int]:
        roster = sum(1 << record for record in records).to_bytes(ROSTER_SIZE, "little")
        ids = {LOCATION_NAME_TO_ID[name]: players for name, players in RECRUITS.items()}
        return sorted(ids[location_id] for location_id in done_locations(snapshot()._replace(roster=roster), set(ids)))

    def test_story_team_does_not_count(self) -> None:
        self.assertEqual(24, len(STORY_ROSTER))
        self.assertEqual([], self.sent(set()))
        self.assertEqual([], self.sent(set(STORY_ROSTER)))

    def test_tiers(self) -> None:
        self.assertEqual([1], self.sent(STORY_ROSTER | {400}))
        self.assertEqual([1, 2, 3, 5], self.sent(STORY_ROSTER | set(range(400, 407))))
        self.assertEqual(sorted(RECRUITS.values()), self.sent(STORY_ROSTER | set(range(2552, 2582))))

    def test_special_recruits(self) -> None:
        ids = {LOCATION_NAME_TO_ID[name]: name for name in SPECIAL_RECRUITS}
        roster = (1 << SPECIAL_RECRUITS["Recruit Bilal Kalil"].record).to_bytes(ROSTER_SIZE, "little")
        self.assertEqual({"Recruit Bilal Kalil"},
                         {ids[i] for i in done_locations(snapshot()._replace(roster=roster), set(ids))})
        self.assertEqual(set(), done_locations(snapshot(), set(ids)))


class TestAllTiers(WorldContents, InazumaEleven3TestBase):
    options = {"recruits": 10, "special_recruits": True}

    def test_contents(self) -> None:
        self.check_locations_and_pool()
        self.assertEqual(10, self.world.fill_slot_data()["recruits"])

    def test_chapters(self) -> None:
        chapters = self.get_items_by_name("Progressive Chapter")
        for number, name in ((3, "Recruit 10 Players"), (6, "Recruit 15 Players"), (7, "Recruit 20 Players"), (9, "Recruit 30 Players")):
            self.assertFalse(self.can_reach_location(name), name)
            self.collect(chapters[self.count("Progressive Chapter"):number])
            self.assertTrue(self.can_reach_location(name), name)


class TestShortGoal(WorldContents, InazumaEleven3TestBase):
    options = {"recruits": 10, "special_recruits": True, "goal_chapter": 4}

    def test_contents(self) -> None:
        self.check_locations_and_pool()
        self.assertEqual(6, self.world.fill_slot_data()["recruits"])
