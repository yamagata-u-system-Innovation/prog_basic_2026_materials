# 第12回 例題：条件の間違い（エラーは出ないのに、結果が違う）
# 仕様：7日間の気温から、25 度以上の日数を表示する。期待する結果：4 日
# わざと間違いを入れてあります。エラーの文は出ません。
def count_over(data, border):
    count = 0
    for d in data:
        if d > border:
            count = count + 1
    return count

temps = [22, 27, 31, 25, 19, 28, 23]
print(f"{count_over(temps, 25)} 日")
