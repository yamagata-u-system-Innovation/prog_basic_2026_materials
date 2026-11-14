# 第8回 例題：平均と合格者数（仕様 → プログラム → トレース）
scores = [72, 58, 90, 65, 81]
total = 0
count = 0
for s in scores:
    total = total + s
    if s >= 70:
        count = count + 1
average = total / len(scores)
print(f"平均 {average} 点、合格 {count} 人")
