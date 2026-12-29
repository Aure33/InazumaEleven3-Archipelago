from ..location_data import CHESTS
from ..locations import included_chests
from . import InazumaEleven3TestBase
from .test_world import WorldContents

BEHIND = [data for data in CHESTS if data.captain_maps is not None]


class TestCaptainChests(WorldContents, InazumaEleven3TestBase):
    options = {"captain_chests": True}

    def test_contents(self) -> None:
        self.check_locations_and_pool()
        self.assertEqual(31, len(BEHIND))
        self.assertEqual(31, len(included_chests(10, True)) - len(included_chests(10)))
        self.assertEqual(1, self.world.fill_slot_data()["captain_chests"])

    def test_region_maps_of_every_release(self) -> None:
        """Kyoto is behind a captain of Nara in Team Ogre Attacks!, of Okinawa in the two other releases."""
        self.collect(self.get_items_by_name("Progressive Chapter"))
        self.assertTrue(self.can_reach_location("Hokkaido - City - Whirlwind"))
        kyoto = "Kyoto - City - Speed Plus"
        self.collect(self.world.create_item("Map of Nara"))
        self.assertTrue(self.can_reach_location("Royal Academy - Royal boots"))
        self.assertFalse(self.can_reach_location(kyoto))
        self.collect(self.world.create_item("Map of Okinawa"))
        self.assertTrue(self.can_reach_location(kyoto))

    def test_nothing_needed_there(self) -> None:
        item = self.world.create_item("Map of Nara")
        for data in BEHIND:
            self.assertFalse(self.world.get_location(data.name).item_rule(item), data)


class TestCaptainChestsShortGoal(WorldContents, InazumaEleven3TestBase):
    """The region maps are in the pool even when no other location asks for them."""
    options = {"captain_chests": True, "goal_chapter": 3}

    def test_contents(self) -> None:
        self.check_locations_and_pool()
        self.assertTrue(self.get_items_by_name("Map of Fukuoka"))


class TestWithoutCaptainChests(WorldContents, InazumaEleven3TestBase):
    def test_contents(self) -> None:
        self.check_locations_and_pool()
        names = {location.name for location in self.multiworld.get_locations(self.player)}
        self.assertFalse(names & {data.name for data in BEHIND})
        self.assertFalse(self.get_items_by_name("Royal boots"))
        self.assertEqual(0, self.world.fill_slot_data()["captain_chests"])
