from types import SimpleNamespace
from unittest import IsolatedAsyncioTestCase, TestCase, mock

from .. import ram
from ..chapters import held_step
from ..client import InazumaEleven3Client, done_locations
from ..location_data import CHESTS, SHOPS
from ..locations import CHEST_ID_BASE, FRIENDLY_IDS, SHOP_GOODS
from ..releases import OTHERS, TEAM_OGRE_ATTACKS, Contents, data_of
from .test_client import snapshot


class TestReleases(TestCase):
    def test_data_of_each_release(self) -> None:
        self.assertIs(TEAM_OGRE_ATTACKS, data_of("Team Ogre Attacks!"))
        self.assertIs(OTHERS, data_of("Bomb Blast"))
        self.assertIs(OTHERS, data_of("Lightning Bolt"))

    def test_every_location_exists(self) -> None:
        numbers = {chest.number for chest in CHESTS}
        self.assertEqual(numbers, set(TEAM_OGRE_ATTACKS.contents))
        self.assertEqual(numbers, set(OTHERS.contents) | set(OTHERS.missing))
        self.assertFalse(set(OTHERS.contents) & set(OTHERS.missing))
        for data in (TEAM_OGRE_ATTACKS, OTHERS):
            self.assertEqual(len(SHOP_GOODS), len(data.goods))
            self.assertEqual(set(data.contents), set(data.places))

    def test_goods_of_a_shop_are_all_different(self) -> None:
        for shop in SHOPS:
            goods = [good.item for good in OTHERS.goods.values() if good.map == shop.map]
            self.assertEqual(len(goods), len(set(goods)), shop.name)

    def test_missing_chest_is_sent_in_its_chapter(self) -> None:
        hidden_hill, first = CHEST_ID_BASE + 91, CHEST_ID_BASE + 12
        ids = {hidden_hill, first}
        self.assertEqual({first}, done_locations(snapshot(step=20150), ids, OTHERS))
        self.assertEqual({first}, done_locations(snapshot(step=held_step(2)), ids, OTHERS))
        self.assertEqual(ids, done_locations(snapshot(step=20200), ids, OTHERS))
        self.assertEqual(set(), done_locations(snapshot(step=20200), ids))  # Team Ogre Attacks! has them

    def test_captain_at_another_place(self) -> None:
        route = bytearray(ram.COMPETITION_ROUTE_SIZE * ram.COMPETITION_ROUTES)
        start = ram.COMPETITION_ROUTE_SIZE + 2 * 9
        route[start:start + 2] = (36).to_bytes(2, "little")
        seen = snapshot()._replace(route=bytes(route))
        farm, brainwashing = FRIENDLY_IDS["Friendly Match - Farm"], FRIENDLY_IDS["Friendly Match - Brainwashing"]
        self.assertEqual({brainwashing}, done_locations(seen, {farm, brainwashing}))
        self.assertEqual({farm}, done_locations(seen, {farm, brainwashing}, OTHERS))


class TestTakeBack(IsolatedAsyncioTestCase):
    async def test_either_of_two_contents(self) -> None:
        """Chest 183 gives item 781 or 782, whichever the release holds: the client takes back the one it saw come."""
        self.assertEqual((Contents(781, "", 1), Contents(782, "", 1)), OTHERS.contents[183])
        ctx = SimpleNamespace(server_locations={CHEST_ID_BASE + 183}, bizhawk_ctx=None)
        opened = bytearray(128)
        opened[183 // 8] |= 1 << 183 % 8
        for item in (781, 782):
            client = InazumaEleven3Client()
            client.data, client.previous = OTHERS, snapshot(step=50000)
            bag = bytearray(1024)
            bag[item] = 1
            with mock.patch("worlds._bizhawk.guarded_write", new=mock.AsyncMock(return_value=True)) as write:
                after = await client.take_back_original_items(
                    ctx, snapshot(step=50000, chests=bytes(opened), inventory=bytes(bag)))
            self.assertEqual(0, after.inventory[item])
            self.assertEqual([(ram.INVENTORY + item, [0], ram.FCRAM)], write.call_args.args[1])
            self.assertFalse(client.pending)
