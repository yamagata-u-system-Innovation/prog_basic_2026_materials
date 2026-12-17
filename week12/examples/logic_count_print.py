# 第12回 例題：条件の True / False を print で見る
# logic_count.py の for の中に、確認用の print を1行足したものです。
def count_over(data, border):
    count = 0
    for d in data:
        print(f"[確認] d={d} 条件={d > border}")
        if d > border:
            count = count + 1
    return count

temps = [22, 27, 31, 25, 19, 28, 23]
print(f"{count_over(temps, 25)} 日")
