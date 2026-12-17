from lark import Lark   #lark kütüphanesini çağırdık
import json

from hoi4_parser.transformer import ParadoxTransformer

with open("hoi4_parser/paradox.lark", encoding="utf-8") as f:
    grammar = f.read()    #lark dosyamızı okuduk ve metni tek seferde grammar içine atadık

parser = Lark(grammar)  #parser = Lark(grammar): dilbilgisinden bir parser üretiyor.
# start parametresi yok, çünkü kuralımızın adı zaten start.

with open("samples/mini.txt", encoding="utf-8-sig") as f:
    text = f.read()

tree = parser.parse(text)#tree = parser.parse(text): metni parse edip bir ağaç döndürüyor.
# Metin dilbilgisine uymazsa burada hata fırlatır.

data = ParadoxTransformer().transform(tree) #dönüşmüş python verisini çevirir
print(data)
with open("data/processed/mini.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)