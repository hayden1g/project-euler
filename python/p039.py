import math

def solve() -> int:
    values = 1000*[0]
    for a in range(1,500):
        for b in range(1,500):
            c = a*a+b*b
            if math.isqrt(c) == math.sqrt(c) and a + b + math.sqrt(c) <= 1000:
                values[a+b+int(math.sqrt(c)) - 1] += 1
    return (1+values.index(max(values)))

if __name__ == "__main__":
    print(solve())