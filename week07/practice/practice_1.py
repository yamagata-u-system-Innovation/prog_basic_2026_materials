# 演習①　読んで説明する
# 実行する前に、①入力・処理・出力の表 ②変数の表 ③n = 3、点数 70, 50, 60 のトレース表 を紙に書く。
# そのあと ▷ で実行し、トレース表の最後の行と表示が一致するか確かめる。

n = int(input("何人分？ "))

passed = 0
for i in range(n):
    score = int(input("点数は？ "))
    if score >= 60:
        passed = passed + 1

print(f"{n} 人中 {passed} 人が合格")
