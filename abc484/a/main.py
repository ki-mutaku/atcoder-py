choco = [30, 30]
b, r = map(int, input().split())
if b >= 0:
    choco[0] -= b
if r >= 0:
    choco[1] -= r

answer = choco[0] * choco[1]
print(answer)
