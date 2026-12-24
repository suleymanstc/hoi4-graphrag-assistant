from pathlib import Path

import pytest

from hoi4_parser.cli import count_mixed
from hoi4_parser.focus_names import find_focuses
from hoi4_parser.parse import parse_text

VICHY = Path("data/raw/hoi4/common/national_focus/vichy_france.txt")


@pytest.mark.skipif(not VICHY.exists(), reason="Oyun dosyaları yok")
def test_vichy_focus_tree():
    data = parse_text(VICHY.read_text(encoding="utf-8-sig"))
    assert len(find_focuses(data)) == 24
    assert count_mixed(data) == 0