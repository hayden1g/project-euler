from sympy import isprime

def solve() -> int:
    count = 1
    for num in range(1,1000000,2):
        num_str = str(num)
        prime = True
        for i in range(len(num_str)):
            newnum = int(num_str[i:] + num_str[:i])
            if not isprime(newnum):
                prime = False
        if prime:
            count += 1
    return count


if __name__ == "__main__":
    print(solve())