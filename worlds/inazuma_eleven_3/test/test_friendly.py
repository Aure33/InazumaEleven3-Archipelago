from unittest import TestCase

from .. import ram
from ..client import done_locations
from ..locations import FRIENDLY_IDS, included_friendlies
from . import InazumaEleven3TestBase
from .test_client import snapshot
from .test_world import WorldContents


class TestFriendlyRecords(TestCase):
    def sent(self, place: int, record: int, route_number: int = 0) -> set[str]:
        route = bytearray(ram.COMPETITION_ROUTE_SIZE * ram.COMPETITION_ROUTES)
        start = ram.COMPETITION_ROUTE_SIZE * route_number + 2 * place
        route[start:start + 2] = record.to_bytes(2, "little")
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

    def test_each_route_has_its_teams(self) -> None:
        self.assertEqual({"Farm"}, self.sent(1, 36, 1))
        self.assertEqual({"Kirkwood", "Kirkwood (Grade A)"}, self.sent(15, 40, 1))
        self.assertEqual({"Team D"}, self.sent(1, 36, 2))

    def test_ids_are_unique(self) -> None:
        self.assertEqual(len(FRIENDLY_IDS), len(set(FRIENDLY_IDS.values())))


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


class TestExtraTeams(WorldContents, InazumaEleven3TestBase):
    options = {"friendly_matches": True, "friendly_match_grades": "a", "friendly_match_extra_teams": True}

    def test_contents(self) -> None:
        self.check_locations_and_pool()
        self.assertEqual(38, len(included_friendlies(10, True, 1, True)))
        self.assertEqual(1, self.world.fill_slot_data()["friendly_match_extra_teams"])

    def test_captain_behind_a_region_map(self) -> None:
        self.collect(self.get_items_by_name("Progressive Chapter"))
        self.assertTrue(self.can_reach_location("Friendly Match - Farm"))
        self.assertFalse(self.can_reach_location("Friendly Match - Shuriken"))
        self.collect(self.world.create_item("Map of Naniwa Land"))
        self.assertTrue(self.can_reach_location("Friendly Match - Shuriken"))
        self.assertFalse(self.can_reach_location("Friendly Match - Royal Academy"))
        self.collect(self.world.create_item("Map of Nara"))
        self.assertTrue(self.can_reach_location("Friendly Match - Royal Academy"))

    def test_nothing_needed_there(self) -> None:
        self.assertFalse(self.world.get_location("Friendly Match - Farm").item_rule(self.world.create_item("Map of Nara")))


class TestExtraTeamsWithoutMatches(WorldContents, InazumaEleven3TestBase):
    options = {"friendly_match_extra_teams": True}

    def test_contents(self) -> None:
        self.check_locations_and_pool()
        self.assertEqual(0, self.world.fill_slot_data()["friendly_match_extra_teams"])


class TestExtraTeamsShortGoal(WorldContents, InazumaEleven3TestBase):
    """A captain's region map is in the pool even when no included chest needs it (test_all_state_can_reach_everything)."""
    options = {"friendly_matches": True, "friendly_match_extra_teams": True, "goal_chapter": 3}

    def test_contents(self) -> None:
        self.check_locations_and_pool()
        self.assertTrue(self.get_items_by_name("Map of Nara"))
