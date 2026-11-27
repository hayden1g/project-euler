import math

def solve(limit: int = 1000000) -> int:
    sum = 0
    for i in range(1,limit):
        b = int(bin(i)[2:])
        if int(str(b)[::-1]) == b and int(str(i)[::-1]) == i:
            sum += i
    return sum


if __name__ == "__main__":
    print(solve())