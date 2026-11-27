import math

def solve() -> int:
    total = 0
    # Since 9!+9!+9!+9!+9!+9!+9! = 2540160, no number above that will
    # ever have a sum big enough. 8 digit numbers will always have a sum
    # of 7 digits.
    for num in range(10, 2540160):
        sum = 0
        for digit in str(num):
            sum += math.factorial(int(digit))
        if sum == num:
            total += num
    return total


if __name__ == "__main__":
    print(solve())