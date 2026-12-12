import unittest

from ..rom import HEADER_SIZE, NCCH_OFFSET, PRODUCT_CODE_OFFSET, PRODUCT_CODES, check_header


def fake_header(product: bytes = b"CTR-P-AXGP") -> bytes:
    header = bytearray(HEADER_SIZE)
    header[0x100:0x104] = b"NCSD"
    header[NCCH_OFFSET + 0x100:NCCH_OFFSET + 0x104] = b"NCCH"
    header[PRODUCT_CODE_OFFSET:PRODUCT_CODE_OFFSET + len(product)] = product
    return bytes(header)


class TestRomCheck(unittest.TestCase):
    def test_three_european_cartridges_are_accepted(self) -> None:
        for code in PRODUCT_CODES:
            check_header(fake_header(code))

    def test_other_games_are_refused(self) -> None:
        with self.assertRaises(ValueError):
            check_header(fake_header(b"CTR-P-AAAA"))
        with self.assertRaises(ValueError):
            check_header(b"\0" * HEADER_SIZE)
        with self.assertRaises(ValueError):
            check_header(fake_header()[:0x100] + b"NCCH" + fake_header()[0x104:])
