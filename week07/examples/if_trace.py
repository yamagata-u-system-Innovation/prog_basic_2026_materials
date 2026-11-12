# 整理②：条件分岐。上から順に調べて、最初に True になった 1 つの道だけ実行
score = int(input("点数は？ "))
if score >= 80:
    rank = "A"
elif score >= 60:
    rank = "B"
else:
    rank = "C"
print(f"{score} 点は {rank}")
