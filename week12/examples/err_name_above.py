# 第12回 例題：エラーの行と、原因の行がずれる例（NameError）
# わざと間違いを入れてあります。エラーが指す行と、本当に直す行をくらべましょう。
scores = [72, 58, 90]
totla = 0
for s in scores:
    total = total + s
print(f"合計は {total}")
