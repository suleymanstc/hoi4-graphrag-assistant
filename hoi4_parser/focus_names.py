import json
from pathlib import Path


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def get_values(block, key):
    return [x["value"] for x in block if isinstance(x, dict) and x["key"] == key]


def find_focuses(data):
    focuses = []
    for tree in get_values(data, "focus_tree"):
        focuses += get_values(tree, "focus")
    focuses += get_values(data, "shared_focus")
    focuses += get_values(data, "joint_focus")
    return focuses

def build_names(texts, folder):
    result = {}
    missing = []
    for path in sorted(Path(folder).glob("*.json")):
        for focus in find_focuses(load_json(path)):
            focus_id = get_values(focus, "id")[0]
            text_keys = get_values(focus, "text")
            if text_keys:
                key = text_keys[0]
            else:
                key = focus_id
            name = texts.get(key)
            desc = texts.get(key + "_desc")
            if name is None:
                missing.append(focus_id)
            result[focus_id] = {"name": name, "desc": desc, "file": path.name}
    return result, missing


if __name__ == "__main__":
    texts = load_json("data/processed/localisation_english.json")
    result, missing = build_names(texts, "data/processed/national_focus")
    print("Odak sayısı:", len(result))
    print("Adı eksik:", len(missing))
    print(missing)
    out_path = Path("data/processed/focus_names.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print("Kaydedildi:", out_path)