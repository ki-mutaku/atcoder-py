import copy
import sys

input = sys.stdin.readline
sys.setrecursionlimit(10**6)


def main():
    n = int(input())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    for i in range(n):
        x = copy.deepcopy(a)
        y = x.pop(i)
        # print(a, y)
        # x.insert(i, 100)
        for j in range(n - 1):
            x[j:j] = [y]
            # print(x)
            if x == b:
                print("Yes")
                return
            x.pop(j)
    print("No")


main()
