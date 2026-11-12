# 3 つの構造を 1 つのプログラムで（仕様 → プログラム → トレース の例）
# 入力：n　処理：1〜n を調べ、偶数なら偶数の合計に、奇数なら奇数の合計に足す　出力：2 つの合計
n = int(input("いくつまで？ "))     # 順次：入力
even_total = 0                      # 順次：箱を 0 で作る
odd_total = 0
for i in range(1, n + 1):           # 繰り返し：1〜n
    if i % 2 == 0:                  # 分岐：偶数なら
        even_total = even_total + i
    else:                           # そうでなければ（奇数なら）
        odd_total = odd_total + i
print(f"偶数の合計 {even_total}、奇数の合計 {odd_total}")   # 順次：出力（n = 6 → 12、9）
