# 第12回 例題：文法のエラー（SyntaxError）全角の空白
# わざと間違いを入れてあります。5行目の * のあとの空白が、全角の空白になっています。
price = 120
count = 3
total = price *　count
print(f"合計は {total} 円")
