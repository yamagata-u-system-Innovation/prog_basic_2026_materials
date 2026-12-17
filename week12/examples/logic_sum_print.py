# 第12回 例題：print を入れて、途中の値を見る
# logic_sum.py の for の中に、確認用の print を1行足したものです。
total = 0
for i in range(1, 5):
    total = total + i
    print(f"[確認] i={i} total={total}")
print(f"合計は {total}")
