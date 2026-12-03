def main():
    n, m = map(int, input().split())
    for i in range(n):
        s = input()
        if s == "o" * m:
            continue
        elif s == "x" * m:
            print("Faucet " + str(i + 1))
            break
        else:
            print("Drain " + str(s.find("x") + 1))
            break


main()
