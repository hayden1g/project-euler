import math

def solve(limit: int = 1000000) -> int:
    sum = 0
    for i in range(1,limit):
        b = bin(i)[2:]
        if b == b[::-1] and int(str(i)[::-1]) == i:
            sum += i
    return sum


if __name__ == "__main__":
    print(solve())