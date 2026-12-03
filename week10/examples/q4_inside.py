# 大問4：total = 0 を for の中に書いた、間違った直し方
# エラーは出ないが、毎周 0 に戻るので「合計 500」になる
prices = [120, 350, 80, 500]
for p in prices:
    total = 0
    if p >= 200:
        total = total + p
print(f"合計 {total}")
