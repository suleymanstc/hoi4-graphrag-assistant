from pathlib import Path
from lark import Lark
import json

from hoi4_parser.transformer import ParadoxTransformer

# 1) Hazırlık: bir kez yapılır
with open("hoi4_parser/paradox.lark", encoding="utf-8") as f:
    grammar = f.read()
parser = Lark(grammar)

folder = Path("data/raw/hoi4/common/national_focus")
files = sorted(folder.glob("*.txt"))

out_dir = Path("data/processed/national_focus")
out_dir.mkdir(parents=True, exist_ok=True)

ok = 0
failed = []

# 2) Döngü: her dosya için tekrarlanır
for path in files:
    try:
        with open(path, encoding="utf-8-sig") as f:
            text = f.read()
        tree = parser.parse(text)
        data = ParadoxTransformer().transform(tree)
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

for name, e in failed[:10]:
    first_line = str(e).splitlines()[0]
    print(name, "→", first_line)