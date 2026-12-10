# 第11回 例題：部品にした後（数える処理を関数にする）
def count_over(data, border):
    count = 0
    for d in data:
        if d >= border:
            count = count + 1
    return count

scores = [55, 80, 60, 42, 91]
temps = [22, 27, 31, 25, 19, 28, 23]
print(f"{count_over(scores, 60)} 人")
print(f"{count_over(temps, 25)} 日")
