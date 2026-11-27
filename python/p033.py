import math

def solve() -> int:
    num = 1
    den = 1
    for n in range(10,100):
        for d in range(10,100):
            n_str = str(n)
            d_str = str(d)
            if d % 10 != 0 and d % 11 != 0 and n % 11 != 0 and d > n:
                if (int(n_str[0]) / int(d_str[1]) == n/d and int(n_str[1]) == int(d_str[0])):
                    num *= n
                    den *= d
                if (int(n_str[1]) / int(d_str[0]) == n/d and int(n_str[0]) == int(d_str[1])):
                    num *= n
                    den *= d
    return den // math.gcd(num, den)


if __name__ == "__main__":
    print(solve())