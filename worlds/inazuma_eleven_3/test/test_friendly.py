from unittest import TestCase

from .. import ram
from ..client import done_locations
from ..locations import FRIENDLY_IDS, included_friendlies
from . import InazumaEleven3TestBase
from .test_client import snapshot
from .test_world import WorldContents


class TestFriendlyRecords(TestCase):
    def sent(self, place: int, record: int) -> set[str]:
        route = bytearray(ram.COMPETITION_ROUTE_SIZE)
        route[2 * place:2 * place + 2] = record.to_bytes(2, "little")
        done = done_locations(snapshot()._replace(route=bytes(route)), set(FRIENDLY_IDS.values()))
        return {name.removeprefix("Friendly Match - ") for name, ap_id in FRIENDLY_IDS.items() if ap_id in done}

    def test_values_seen_in_the_game(self) -> None:
        # All-Girls: 1-0 and 2-0 give 36, 3-0 and 5-1 give 40, 5-0 gives 44, a defeat 0 (research/decisions.md, C82)
        self.assertEqual(set(), self.sent(1, 0))
        self.assertEqual({"All-Girls"}, self.sent(1, 36))
        self.assertEqual({"All-Girls", "All-Girls (Grade A)"}, self.sent(1, 40))
        self.assertEqual({"All-Girls", "All-Girls (Grade A)", "All-Girls (Grade S)"}, self.sent(1, 44))
        self.assertEqual({"Big Waves"}, self.sent(6, 3 << 5 | 4))

    def test_team_waiting_for_its_item_is_not_a_win(self) -> None:
        self.assertEqual(set(), self.sent(1, 2))


class TestFriendlyMatches(WorldContents, InazumaEleven3TestBase):
    options = {"friendly_matches": True, "friendly_match_grades": "a_and_s"}

    def test_contents(self) -> None:
        self.check_locations_and_pool()
        self.assertEqual(15, len(included_friendlies(10, True, 2)))
        slot_data = self.world.fill_slot_data()
        self.assertEqual((1, 2), (slot_data["friendly_matches"], slot_data["friendly_match_grades"]))

    def test_grade_s_holds_nothing_needed(self) -> None:
        item = self.world.create_item("Map of Nara")
        self.assertFalse(self.world.get_location("Friendly Match - All-Girls (Grade S)").item_rule(item))
        self.assertTrue(self.world.get_location("Friendly Match - All-Girls (Grade A)").item_rule(item))


class TestFriendlyWinsOnly(WorldContents, InazumaEleven3TestBase):
    options = {"friendly_matches": True, "goal_chapter": 5}

    def test_contents(self) -> None:
        self.check_locations_and_pool()
        self.assertEqual({"Friendly Match - All-Girls", "Friendly Match - Neo National"},
                         set(included_friendlies(5, True, 0)))


class TestGradesWithoutMatches(WorldContents, InazumaEleven3TestBase):
    options = {"friendly_match_grades": "a_and_s"}

    def test_contents(self) -> None:
        self.check_locations_and_pool()
        self.assertEqual({}, included_friendlies(10, False, 2))
        self.assertEqual(0, self.world.fill_slot_data()["friendly_match_grades"])
