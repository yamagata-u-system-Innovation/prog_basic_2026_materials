# 第11回 例題：定義しただけでは動かない（実行の順番）
print("はじめ")

def greet():
    print("こんにちは")

print("まんなか")
greet()
print("おわり")
