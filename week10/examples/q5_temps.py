# 大問5：25 度以上の日数と、7日間の平均気温
temps = [22, 27, 31, 25, 19, 28, 23]
days = 0
total = 0
for t in temps:
    total = total + t
    if t >= 25:
        days = days + 1
average = total / len(temps)
print(f"25 度以上は {days} 日、平均 {average} 度")
