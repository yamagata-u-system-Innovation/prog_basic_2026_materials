# 第11回 例題：関数の中で if を使う（判定する関数）
def judge(score):
    if score >= 60:
        result = "合格"
    else:
        result = "不合格"
    return result

print(judge(75))
print(judge(60))
print(judge(42))
