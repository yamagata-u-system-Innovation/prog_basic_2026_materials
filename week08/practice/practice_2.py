# 練習②　リストの合計を書きかえよう
# temps は、ある1週間の最高気温（度）。
temps = [18, 25, 31, 22, 29, 33, 24]
total = 0
for t in temps:
    total = total + t
print(f"合計 {total}")
