from pathlib import Path
from lark import Lark
import json
import argparse

from hoi4_parser.transformer import ParadoxTransformer

def count_mixed(v):
    if isinstance(v, list):
        has_pair = any(isinstance(x, dict) for x in v)
        has_bare = any(not isinstance(x, dict) for x in v)
        n = 1 if (has_pair and has_bare) else 0
        for x in v:
            n += count_mixed(x)
        return n
    if isinstance(v, dict):
        return count_mixed(v["value"])
    return 0

def main():
    # 1) Hazırlık: bir kez yapılır
    arg_parser = argparse.ArgumentParser(description="HOI4 odak dosyalarını JSON'a çevirir")
    arg_parser.add_argument("game_dir", help="Hearts of Iron IV oyun klasörü")
    arg_parser.add_argument("--out", default="data/processed/national_focus", help="JSON çıktı klasörü")
    args = arg_parser.parse_args()
    print("Oyun klasörü:", args.game_dir)

    with open(Path(__file__).parent / "paradox.lark", encoding="utf-8") as f:
        grammar = f.read()
    parser = Lark(grammar)

    folder = Path(args.game_dir) / "common" / "national_focus"
    if not folder.is_dir():
        print("Klasör bulunamadı:", folder)
        return

    files = sorted(folder.glob("*.txt"))

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    ok = 0
    failed = []
    suspicious = []

    # 2) Döngü: her dosya için tekrarlanır
    for path in files:
        try:
            with open(path, encoding="utf-8-sig") as f:
                text = f.read()
            tree = parser.parse(text)
            data = ParadoxTransformer().transform(tree)

            m = count_mixed(data)
            if m > 0:
                suspicious.append((path.name, m))

            cikti = out_dir / (path.stem + ".json")

            with open(cikti, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            ok += 1
        except Exception as e:
            failed.append((path.name, e))

    # 3) Özet
    print("Toplam:", len(files))
    print("Başarılı:", ok)
    print("Hatalı:", len(failed))
    print("Şüpheli:", len(suspicious))

    for name, e in failed[:10]:
        first_line = str(e).splitlines()[0]
        print(name, "→", first_line)

    for name, m in suspicious[:10]:
        print(name, "→", m, "karışık liste")

if __name__ == "__main__":
    main()