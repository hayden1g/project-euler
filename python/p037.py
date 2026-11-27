from sympy import isprime

def solve() -> int:
    primes = 0
    n = 11
    sum = 0
    while primes < 11:
        digits = len(str(n))
        p = False
        if isprime(n):
            #leftright
            p = True
            num = n
            for i in range(digits-1, 0, -1):
                num = n % 10**i
                if not (isprime(num)) or num == 1:
                    p = False
            #rightleft
            for i in range(1,digits):
                if not isprime(int(str(n)[:digits-i])):
                    p = False
            if int(str(n)[:1]) == 1:
                p = False
        if p is True:
            primes += 1
            sum += n
        n += 2
    return sum


if __name__ == "__main__":
    print(solve())