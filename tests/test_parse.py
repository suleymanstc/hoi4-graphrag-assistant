from hoi4_parser.parse import parse_text


def get_value(text):
    return parse_text(text)[0]["value"]


def test_simple_pair():
    assert parse_text("x = 18") == [{"key": "x", "op": "=", "value": 18}]


def test_date_stays_whole():
    assert get_value("date = 1965.1.1.1") == "1965.1.1.1"


def test_negative_number():
    assert get_value("y = -5") == -5


def test_list_of_words():
    assert get_value("filters = { A B }") == ["A", "B"]


def test_comment_is_ignored():
    assert parse_text("# yorum\nx = 1") == parse_text("x = 1")


def test_extra_closing_brace_is_ignored():
    assert parse_text("x = 1 }") == parse_text("x = 1")