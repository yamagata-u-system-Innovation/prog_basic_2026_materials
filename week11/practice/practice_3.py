# 練習③　リストを調べる関数を作ろう
# steps は、ある5日間の歩数（歩）。
# ① 読む　実行する前に、表示される文を紙に書く。
# ② 変える　境目を 8000 に変えて実行する。何日になる？
# ③ 作る　条件に合う値の「合計」を返す関数 total_over(data, border) を作り、
#         total_over(steps, 10000) の結果を表示する。
# ④ 試す　prices = [120, 350, 80, 500, 240] を足して、200 円以上の個数と合計を、
#         同じ2つの関数で表示する。

def count_over(data, border):
    count = 0
    for d in data:
        if d >= border:
            count = count + 1
    return count

steps = [8200, 12000, 10000, 6400, 15300]
print(f"{count_over(steps, 10000)} 日")
