# 第8回 例題：合計と平均を求める
scores = [72, 58, 90, 65, 81]
total = 0
for s in scores:
    total = total + s
average = total / len(scores)
print(f"合計 {total}、平均 {average}")
