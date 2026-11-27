import math

def solve() -> int:
    values = 1000*[0]
    for a in range(1,500):
        for b in range(1,500):
            c_sq = a*a+b*b
            if math.isqrt(c_sq)**2 == c_sq and a + b + math.sqrt(c_sq) <= 1000:
                values[a+b+int(math.sqrt(c_sq)) - 1] += 1
    return (1+values.index(max(values)))

if __name__ == "__main__":
    print(solve())