import math
from sympy import isprime

def isPandigital(num):
    digits = []
    for i in range(len(str(num))):
        digits.append(1+i)
    d = []
    for n in str(num):
        d.append(int(n))
    if sorted(d) == digits:
        return True
    else:
        return False
def solve() -> int:
    max = 0
    for i in range(11,9999999,2):
        if isPandigital(i) and isprime(i):
            max = i
    return max

if __name__ == "__main__":
    print(solve())