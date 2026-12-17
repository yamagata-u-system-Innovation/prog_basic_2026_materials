# 第12回 例題：関数の中で止まったときのエラーの文（ZeroDivisionError）
# わざとエラーが出るようにしてあります。エラーの文に line が2つ出ることを見ましょう。
def average(data):
    total = 0
    for d in data:
        total = total + d
    return total / len(data)

scores = [70, 60, 80]
empty = []
print(average(scores))
print(average(empty))
