# 大問4：正しく直したプログラム（合計 850 と表示される）
prices = [120, 350, 80, 500]
total = 0
for p in prices:
    if p >= 200:
        total = total + p
print(f"合計 {total}")
