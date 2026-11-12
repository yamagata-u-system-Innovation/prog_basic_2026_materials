# 確認問題③（繰り返し）の 4 問。予想してから実行する
print("(1)")
for i in range(4):
    print(i)

print("(2)")
total = 0
for i in range(1, 4):
    total = total + i
print(total)

print("(3)")
count = 0
for i in range(1, 11):
    if i % 3 == 0:
        count = count + 1
print(count)

print("(4)")
for i in range(3):
    print("A")
print("B")
