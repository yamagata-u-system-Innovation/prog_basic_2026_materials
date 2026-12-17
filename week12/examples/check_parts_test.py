# 第12回 例題：部品を1つずつ確かめる
# check_parts.py の3つの関数を、答えが分かっている小さなデータで呼び出します。
# 期待する値と違う関数に、間違いがあります。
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

print(total_of([1, 2, 3]))         # 期待する値：6
print(average_of([1, 2, 3]))       # 期待する値：2.0
print(count_over([1, 2, 3], 2))    # 期待する値：2
