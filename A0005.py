N = int(input())
A, B, C = map(int, input().split())

if A + B + C >= N:
    print("YES")
else:
    print("NO")