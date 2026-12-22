from lose import FIELDS, next_orders, parse


def test_parse_and_orders():
    values = {"mode": "36 00 00 00", "phase": "03", "goals": "00 01", "map": "6D 72 31 39 69 30 33 00"}
    now = parse("\n".join(f"read {address} : {values.get(name, '00 ' * size)}"
                          for name, (address, size) in FIELDS.items()))
    assert (now["mode"], now["phase"], now["goals"], now["map"]) == (54, 3, (0, 1), "mr19i03")
    assert next_orders(now, False)[0].startswith("touch 90 220")
    assert next_orders(now | {"phase": 4}, False)[0].startswith("touch 60 220")
    assert next_orders(now | {"mode": 131}, True)[0] == "press B 8"
