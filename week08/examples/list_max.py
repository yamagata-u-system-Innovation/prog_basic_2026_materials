# 第8回 例題：（読めれば十分）いちばん大きい値をさがす
scores = [72, 58, 90, 65, 81]
biggest = scores[0]
for s in scores:
    if s > biggest:
        biggest = s
print(f"最高点は {biggest}")
