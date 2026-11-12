# 整理③：繰り返しの中の分岐。if の中身は空白 8 つ
count = 0
total = 0
for i in range(1, 11):
    if i % 3 == 0:
        count = count + 1
        total = total + i
print(f"3 の倍数は {count} 個、合計 {total}")   # 3 個、合計 18
