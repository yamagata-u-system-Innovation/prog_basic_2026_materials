# 大問3のプログラムに、トレース表と同じ内容を表示する行を足したもの
scores = [55, 80, 60, 42, 91]
count = 0
total = 0
for s in scores:
    if s >= 60:
        count = count + 1
        total = total + s
    print(f"s は {s}、条件は {s >= 60}、count は {count}、total は {total}")
print(f"{count} 人、合計 {total}")
