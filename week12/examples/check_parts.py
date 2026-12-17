# 第12回 例題：部品（関数）が3つあるプログラム。結果が違う
# 仕様：5日間の歩数から、合計・平均・8000 歩以上の日数を表示する。
# 期待する結果：合計 40000 歩 / 平均 8000.0 歩 / 8000 歩以上は 3 日
# わざと間違いを入れてあります。どの関数が間違っているでしょうか。
def total_of(data):
    total = 0
    for d in data:
        total = d
    return total

def average_of(data):
    return total_of(data) / len(data)

def count_over(data, border):
    count = 0
    for d in data:
        if d >= border:
            count = count + 1
    return count

steps = [8200, 12000, 6400, 8000, 5400]
print(f"合計 {total_of(steps)} 歩")
print(f"平均 {average_of(steps)} 歩")
print(f"8000 歩以上は {count_over(steps, 8000)} 日")
