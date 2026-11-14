# 第8回 例題：条件に合うものだけを集める
scores = [72, 58, 90, 65, 81]
passed = []
for s in scores:
    if s >= 70:
        passed.append(s)
print(passed)
print(f"{len(passed)} 人")
