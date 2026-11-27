import math

def solve() -> int:
    d = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    max = ""
    # Number must be 4 digits, or else it wont fit.
    # Some 5 digit numbers can fit, but only < 50k.
    # We can see in the example given that the biggest 
    # pandigital number must start with a 9, so these 
    # are eliminated.
    for i in range(1,10000):
        digits = []
        mult = 1
        stop = False
        while not stop:
            num = i * mult
            for digit in str(num):
                digits.append(int(digit))
                if len(digits) == 9:
                    stop = True
                    break
            mult += 1
        if sorted(digits) == d:
            max = ""
            for i in digits:
                max += str(i)
    return int(max)


if __name__ == "__main__":
    print(solve())