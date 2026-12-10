# 第11回 例題：（読めれば十分）関数の中から、別の関数を呼ぶ
def total_of(data):
    total = 0
    for d in data:
        total = total + d
    return total

def average_of(data):
    return total_of(data) / len(data)

scores = [72, 58, 90, 65, 81]
print(total_of(scores))
print(average_of(scores))
