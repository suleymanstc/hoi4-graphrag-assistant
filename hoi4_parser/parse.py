from lark import Lark   #lark kütüphanesini çağırdık

with open("hoi4_parser/paradox.lark", encoding="utf-8") as f:
    grammar = f.read()    #lark dosyamızı okuduk ve metni tek seferde grammar içine atadık

parser = Lark(grammar)  #parser = Lark(grammar): dilbilgisinden bir parser üretiyor.
# start parametresi yok, çünkü kuralımızın adı zaten start.

with open("data/raw/hoi4/common/national_focus/vichy_france.txt", encoding="utf-8-sig") as f:
    text = f.read()

tree = parser.parse(text)#tree = parser.parse(text): metni parse edip bir ağaç döndürüyor.
# Metin dilbilgisine uymazsa burada hata fırlatır.

print(tree.pretty()) #ağacı girintili, okunabilir bir şekilde yazdırıyor.