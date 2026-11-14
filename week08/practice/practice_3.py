# 練習③　条件に合うものを集めよう
# prices は、商品の値段（円）。
prices = [120, 350, 80, 500, 240]
cheap = []
for p in prices:
    if p <= 200:
        cheap.append(p)
print(cheap)
print(f"{len(cheap)} 個")
