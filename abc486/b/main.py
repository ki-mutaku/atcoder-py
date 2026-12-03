def main():
    n, m = map(int, input().split())
    a = list(map(int, input().split()))
    x, y = (0, 0)
    for i in range(m):
        x, y = map(int, input().split())
        a.remove(x)
        a.append(y)
    a = sorted(a)
    print(*a)


main()
