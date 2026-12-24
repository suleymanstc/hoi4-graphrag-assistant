from hoi4_parser.cli import count_mixed


def test_bare_list_is_not_mixed():
    data = ["A", "B"]
    assert count_mixed(data) == 0


def test_mixed_list_is_counted():
    data = ["A", {"key": "x", "op": "=", "value": 1}]
    assert count_mixed(data) == 1