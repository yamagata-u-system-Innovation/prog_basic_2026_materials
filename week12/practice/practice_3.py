# 練習③　間違っている部品（関数）をさがそう
# 仕様：5人の点数から、合計・60 点以上の人数・判定を表示する。
#       判定は、合計が 300 点以上なら「目標達成」、そうでなければ「あと少し」。
# 期待する結果：
#   合計 330 点
#   60 点以上は 4 人
#   目標達成
# このプログラムは、エラーは出ないのに、結果が違う。間違いは、3つの関数のうち1つにある。
# ① 実行する　表示された結果と、期待する結果をくらべる。
# ② 確かめる　いちばん下の「部品を1つずつ確かめる」の3行の、先頭の # と空白1つを消して実行する。
#             右に書いてある「期待する値」と表示をくらべ、違う関数を見つける。
# ③ 直す　　　その関数の中だけを見て、間違いを1か所直す。②と、最初の3行の表示を確かめる。
# ④ 試す　　　scores を [50, 59, 61] に変える。期待する結果を先に紙に書いてから実行する。

def total_of(data):
    total = 0
    for d in data:
        total = total + d
    return total

def count_over(data, border):
    count = 0
    for d in data:
        if d >= border:
            count = count + 1
        return count

def judge(total, goal):
    if total >= goal:
        result = "目標達成"
    else:
        result = "あと少し"
    return result

scores = [72, 60, 45, 88, 65]
total = total_of(scores)
print(f"合計 {total} 点")
print(f"60 点以上は {count_over(scores, 60)} 人")
print(judge(total, 300))

# 部品を1つずつ確かめる（答えが分かっている小さなデータで呼び出す）
# print(total_of([1, 2, 3]))         # 期待する値：6
# print(count_over([1, 2, 3], 2))    # 期待する値：2
# print(judge(300, 300))             # 期待する値：目標達成
