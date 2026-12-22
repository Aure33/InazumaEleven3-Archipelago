from unittest import TestCase

from ..client import done_locations
from ..locations import CHALLENGES, LOCATION_NAME_TO_ID
from . import InazumaEleven3TestBase
from .test_client import snapshot
from .test_world import WorldContents


class TestChallengeCounter(TestCase):
    def sent(self, wins: int, story_step: int) -> list[int]:
        ids = {LOCATION_NAME_TO_ID[name]: tier for name, tier in CHALLENGES.items()}
        done = done_locations(snapshot()._replace(challenge_wins=wins, story_step=story_step), set(ids))
        return sorted(ids[location_id] for location_id in done)

    def test_story_challenges_do_not_count(self) -> None:
        # (story step, wins) after winning every challenge of the story and no other (research/decisions.md, C84)
        for step, wins in ((10040, 0), (10400, 1), (11200, 2), (11400, 3), (30300, 4), (71500, 5), (90700, 6),
                           (100500, 7), (100600, 8), (100700, 9), (110200, 9)):
            self.assertEqual([], self.sent(wins, step), step)

    def test_not_early_between_the_win_and_the_next_story_step(self) -> None:
        for step, wins in ((10300, 1), (11100, 2), (11200, 3), (30200, 4), (71400, 5), (90600, 6), (100600, 9)):
            self.assertEqual([], self.sent(wins, step), step)

    def test_tiers(self) -> None:
        self.assertEqual([1], self.sent(3 + 1, 20200))
        self.assertEqual([1, 3], self.sent(3 + 4, 20200))
        self.assertEqual(sorted(CHALLENGES.values()), self.sent(9 + 50, 110200))


class TestAllTiers(WorldContents, InazumaEleven3TestBase):
    options = {"challenge_wins": 10}

    def test_contents(self) -> None:
        self.check_locations_and_pool()
        self.assertEqual(10, self.world.fill_slot_data()["challenge_wins"])

    def test_wait_for_chapter_2(self) -> None:
        self.assertFalse(self.can_reach_location("Win 1 Challenge"))
        self.collect(self.get_items_by_name("Progressive Chapter")[:1])
        self.assertTrue(self.can_reach_location("Win 50 Challenges"))


class TestNoTierInChapter1(WorldContents, InazumaEleven3TestBase):
    options = {"challenge_wins": 10, "goal_chapter": 1}

    def test_contents(self) -> None:
        self.check_locations_and_pool()
        self.assertEqual(0, self.world.fill_slot_data()["challenge_wins"])
