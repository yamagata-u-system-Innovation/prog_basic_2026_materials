# 練習②　return のある関数を書きかえよう
# ① 読む　実行する前に、表示される文を紙に書く。
# ② 変える　area(3, 4) を area(6, 5) に変えて実行する。
# ③ 足す　b = area(2, 5) を足して、a + b を「合計は ○」と表示する。
# ④ 試す　三角形の面積（底辺 × 高さ ÷ 2）を返す関数 triangle(base, height) を作り、
#         triangle(6, 5) の結果を表示する。

def area(width, height):
    result = width * height
    return result

a = area(3, 4)
print(f"面積は {a}")
