from types import SimpleNamespace
from unittest import IsolatedAsyncioTestCase, TestCase
from unittest.mock import patch

from .. import other_releases, ram
from ..client import InazumaEleven3Client
from ..releases import OTHERS, TEAM_OGRE_ATTACKS, Release
from ..shop_items import LANGUAGE_ITEM, SHOP_ITEMS
from ..shops import (FIRST_RECORD, find_table, language_of, name_of, offer_name, price_of, record_address, renamed,
                     scramble, unscramble)
from .test_client import snapshot


class TestRecords(TestCase):
    def test_scramble(self) -> None:
        record = bytes(range(100, 100 + ram.ITEM_RECORD_SIZE))
        self.assertEqual(record, unscramble(scramble(record)))
        # The start of item.dat (C8): scrambling is the game's own, not only its own inverse.
        self.assertEqual("7ba7adadada7adad8eadadadadadadad", FIRST_RECORD[:16].hex())

    def test_names(self) -> None:
        record = bytes(range(1, ram.ITEM_RECORD_SIZE + 1))
        self.assertEqual(b"Lamp (Axel)", name_of(renamed(record, offer_name("Lamp", "Axel"))))
        self.assertEqual(b"65 Friendship (Mark)", offer_name("65 Friendship Points", "Mark"))
        long = renamed(record, offer_name("A very long name of item indeed", "Axel"))
        self.assertEqual(ram.ITEM_NAME_SIZE - 1, len(name_of(long)))
        self.assertEqual(record[ram.ITEM_NAME_SIZE:], long[ram.ITEM_NAME_SIZE:])

    def test_every_good_is_known(self) -> None:
        for data in (TEAM_OGRE_ATTACKS, OTHERS):
            sold = {good.item for good in data.goods.values()}
            self.assertLessEqual(sold, SHOP_ITEMS.keys())
            self.assertNotIn(LANGUAGE_ITEM, sold)
        self.assertTrue(all(len(name) < ram.ITEM_NAME_SIZE for _, names in SHOP_ITEMS.values() for name in names))


class FakeMemory:
    """The table of the items of a release, in one language, at `table`."""

    def __init__(self, data: Release, language: int, table: int) -> None:
        self.cells: dict[int, bytes] = {}
        self.area = bytearray(ram.ITEM_TABLE_AREA_SIZE)
        prices = {good.item: good.price for good in data.goods.values()}
        for item in SHOP_ITEMS:
            record = bytearray(ram.ITEM_RECORD_SIZE)
            record[ram.ITEM_PRICE:ram.ITEM_PRICE + 2] = prices.get(item, 0).to_bytes(2, "little")
            self.cells[record_address(table, item, data is TEAM_OGRE_ATTACKS)] = scramble(
                renamed(bytes(record), SHOP_ITEMS[item][1][language]))
        start = table - ram.ITEM_TABLE_AREA
        self.area[start:start + len(FIRST_RECORD)] = FIRST_RECORD
        self.writes = 0

    async def read(self, _ctx: object, wanted: list[tuple[int, int, str]]) -> list[bytes]:
        if sum(size * 4 // 3 + 80 for _, size, _ in wanted) > 0x10000:
            raise ValueError("the answer of BizHawk would be too long")
        return [self.cells[address] if address in self.cells
                else bytes(self.area[address - ram.ITEM_TABLE_AREA:][:size]) for address, size, _ in wanted]

    async def guarded_write(self, _ctx: object, writes: list[tuple[int, bytes, str]], _guards: list) -> bool:
        self.writes += 1
        self.cells.update({address: data for address, data, _ in writes})
        return True


class TestShopNames(IsolatedAsyncioTestCase):
    async def visit(self, client: InazumaEleven3Client, memory: FakeMemory, ctx: SimpleNamespace, room: str) -> None:
        with (patch("worlds._bizhawk.read", memory.read), patch("worlds._bizhawk.guarded_write", memory.guarded_write)):
            await client.set_shop_names(ctx, snapshot()._replace(map_code=room.encode() + b"\0"))

    async def test_names_in_the_shop_and_back(self) -> None:
        for data, table in ((TEAM_OGRE_ATTACKS, 0x12B3400), (OTHERS, 0x12B2280)):
            for language in range(3):
                with self.subTest(table=table, language=language):
                    await self.check_release(data, table, language)

    async def check_release(self, data: Release, table: int, language: int) -> None:
        memory = FakeMemory(data, language, table)
        original = dict(memory.cells)
        room = next(good.map for good in data.goods.values())
        shop = {location: good for location, good in data.goods.items() if good.map == room}
        ctx = SimpleNamespace(
            bizhawk_ctx=None, player_names={2: "Axel"}, checked_locations=set(), locations_checked=set(),
            server_locations=set(data.goods), item_names=SimpleNamespace(lookup_in_slot=lambda item, player: "Lamp"),
            locations_info={location: SimpleNamespace(item=7, player=2) for location in data.goods})
        client = InazumaEleven3Client()
        client.data, client.renamed = data, {good.item for good in data.goods.values()}

        def shown() -> dict[int, bytes]:
            ogre = data is TEAM_OGRE_ATTACKS
            return {good.item: name_of(unscramble(memory.cells[record_address(table, good.item, ogre)]))
                    for good in data.goods.values()}

        await self.visit(client, memory, ctx, room)
        sold = {good.item for good in shop.values()}
        for item, name in shown().items():
            self.assertEqual(b"Lamp (Axel)" if item in sold else SHOP_ITEMS[item][1][language], name)
        await self.visit(client, memory, ctx, room)
        self.assertEqual(1, memory.writes)  # nothing to change: nothing written

        location, good = next(iter(shop.items()))
        ctx.locations_checked = {location}
        await self.visit(client, memory, ctx, room)
        self.assertEqual(SHOP_ITEMS[good.item][1][language], shown()[good.item])

        await self.visit(client, memory, ctx, "mr02b01")
        self.assertEqual(original, memory.cells)
        self.assertFalse(client.renamed)

    async def test_an_unknown_table_is_left_alone(self) -> None:
        memory = FakeMemory(TEAM_OGRE_ATTACKS, 0, 0x12B3400)
        memory.cells = {address: scramble(bytes(ram.ITEM_RECORD_SIZE)) for address in memory.cells}
        client = InazumaEleven3Client()
        client.renamed = {good.item for good in TEAM_OGRE_ATTACKS.goods.values()}
        ctx = SimpleNamespace(bizhawk_ctx=None, server_locations=set(), checked_locations=set(), locations_checked=set(),
                              locations_info={})
        await self.visit(client, memory, ctx, "mr02b01")
        self.assertEqual(0, memory.writes)
        self.assertIsNone(client.item_table)

    def test_language_and_place(self) -> None:
        record = bytes(ram.ITEM_RECORD_SIZE)
        for number, name in enumerate(SHOP_ITEMS[LANGUAGE_ITEM][1]):
            self.assertEqual(number, language_of(renamed(record, name)))
        self.assertIsNone(language_of(record))
        self.assertEqual(0, price_of(record))
        self.assertIsNone(find_table(bytes(1000)))
        self.assertEqual(ram.ITEM_TABLE_AREA + 9, find_table(bytes(9) + FIRST_RECORD))
        self.assertEqual((46, 968), other_releases.ADDED_ITEMS)
