import sys

import numpy as np

input = sys.stdin.readline
sys.setrecursionlimit(10**6)


def main():
    n = int(input())
    a = list(map(int, input().split()))
    print(n, a)
    np.array(a)


main()
