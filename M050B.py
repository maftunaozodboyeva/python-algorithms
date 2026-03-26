n = int(input())
yigindi = 0
for i in range(n):
    if i % 3 == 0 or i % 5 == 0 or i % 7 == 0:
        yigindi += i
print(yigindi)