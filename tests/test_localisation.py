from hoi4_parser.localisation import read_file


def test_read_file_with_bom(tmp_path):
    path = tmp_path / "ornek.yml"
    path.write_text('l_english:\n VICHY: "Vichy France"\n', encoding="utf-8-sig")

    texts, skipped = read_file(path)

    assert texts == {"VICHY": "Vichy France"}
    assert skipped == ["l_english:"]