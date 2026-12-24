import re
import json
from pathlib import Path

LINE = re.compile(r'^\s*([^\s:]+):\d*\s*"(.*)"')

def read_file(path):
    texts = {}
    skipped = []
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            match = LINE.search(line)
            if match:
                texts[match.group(1)] = match.group(2)
            elif line.strip() and not line.strip().startswith("#"):
                skipped.append(line.strip())
    return texts, skipped

def read_all(folder):
    all_texts = {}
    all_skipped = []
    conflicts = []
    for path in sorted(Path(folder).rglob("*.yml")):
        texts, skipped = read_file(path)
        for key, text in texts.items():
            if key in all_texts and all_texts[key] != text:
                conflicts.append(key)
            all_texts[key] = text
        for line in skipped:
            if line != "l_english:":
                all_skipped.append((path.name, line))
    return all_texts, all_skipped, conflicts


if __name__ == "__main__":
    texts, skipped, conflicts = read_all("data/raw/hoi4/localisation/english")
    print("Metin sayısı:", len(texts))
    print("Vichy:", texts.get("vichy_french_focus"))
    print("Atlanan:", len(skipped))
    print(skipped[:10])
    print("Çakışan:", len(conflicts))
    print(conflicts[:10])

    out_path = Path("data/processed/localisation_english.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(texts, f, ensure_ascii=False, indent=2)
    print("Kaydedildi:", out_path)