from pathlib import Path
import json

from lark import Lark

from hoi4_parser.transformer import ParadoxTransformer

grammar = (Path(__file__).parent / "paradox.lark").read_text(encoding="utf-8")
parser = Lark(grammar)


def parse_text(text):
    tree = parser.parse(text)
    data =  ParadoxTransformer().transform(tree)
    return data


if __name__ == "__main__":
    with open("samples/mini.txt", encoding="utf-8-sig") as f:
        text = f.read()
    data = parse_text(text)
    print(data)
    with open("data/processed/mini.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)