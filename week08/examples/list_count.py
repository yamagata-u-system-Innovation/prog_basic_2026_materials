# 第8回 例題：条件に合うものだけ数える
scores = [72, 58, 90, 65, 81]
count = 0
for s in scores:
    if s >= 70:
        count = count + 1
print(f"70 点以上は {count} 人")
