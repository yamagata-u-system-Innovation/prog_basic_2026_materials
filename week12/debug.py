# A12：バグを直して、デバッグの記録を書く
#
# 仕様：1週間（7日間）の気温のリストから、平均気温と、真夏日（30 度以上）の日数を表示する。
# 期待する結果（手で計算したもの）：
#   平均気温は 29.0 度
#   真夏日は 4 日
#
# このプログラムには、間違いが 3 つあります。
# エラーの文が出て止まるものと、エラーは出ないのに結果が違うものがあります。
#
# 手順1　まず、何も変えずに実行する。エラーの文が出ることを確かめる。
# 手順2　エラーのいちばん下の行と line を読み、1か所だけ直して、もう一度実行する。
#        直すたびに、answer.md の「1. デバッグの記録」に書く。
# 手順3　エラーが出なくなったら、表示と「期待する結果」をくらべる。
#        違っていたら、確認用の print を入れて、どこで値がずれるかをさがす。
# 手順4　期待する結果と同じになったら、確認用の print に # をつける（または消す）。
# 手順5　いちばん下に、自分で決めた7日間の気温 my_temps を足して確かめる（TASK.md を読む）。

def average(data):
    total = 0
    for d in data:
        total = total + d
    return totel / len(data)

def count_over(data, border):
    count = 0
    for d in data:
        if d >= border:
            count = count + d
    return count

temps = [28, 30, 33, 26, 31, 25, 30]
avg = average(temps)
print("平均気温は " + avg + " 度")
print(f"真夏日は {count_over(temps, 30)} 日")
