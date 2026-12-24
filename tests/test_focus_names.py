import json

from hoi4_parser.focus_names import build_names, find_focuses, get_values
from hoi4_parser.parse import parse_text


def test_find_focuses_outside_focus_tree():
    text = """
    focus_tree = { focus = { id = A } }
    shared_focus = { id = B }
    joint_focus = { id = C }
    """
    focuses = find_focuses(parse_text(text))
    ids = [get_values(focus, "id")[0] for focus in focuses]
    assert ids == ["A", "B", "C"]


def test_text_key_is_used_for_name(tmp_path):
    data = parse_text("shared_focus = { id = A text = B }")
    (tmp_path / "ornek.json").write_text(json.dumps(data), encoding="utf-8")
    texts = {"A": "Yanlış ad", "B": "Doğru ad"}

    result, missing = build_names(texts, tmp_path)

    assert result["A"]["name"] == "Doğru ad"
    assert missing == []