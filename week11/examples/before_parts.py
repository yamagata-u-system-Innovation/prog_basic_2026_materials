# 第11回 例題：部品にする前（同じ形の処理を2回書いている）
scores = [55, 80, 60, 42, 91]
count = 0
for s in scores:
    if s >= 60:
        count = count + 1
print(f"{count} 人")

temps = [22, 27, 31, 25, 19, 28, 23]
days = 0
for t in temps:
    if t >= 25:
        days = days + 1
print(f"{days} 日")
