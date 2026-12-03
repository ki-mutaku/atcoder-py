import sys

input = sys.stdin.readline
sys.setrecursionlimit(10**6)


def main():
    n = int(input())
    a = list(map(int, input().split()))
    # print(n, a)
    # print(9 not in a)
    
    if 9 not in a:
        print(-1)
        return

    sorted_a = sorted(a)
    # print(sorted_a)
    print(sorted_a[0])


main()
