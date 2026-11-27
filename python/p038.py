import math

def solve() -> int:
    d = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    best = 0
    # Number must be 4 digits, or else it wont fit.
    # Some 5 digit numbers can fit, but only < 50k.
    # We can see in the example given that the biggest 
    # pandigital number must start with a 9, so these 
    # are eliminated.
    for i in range(1,10000):
        digits = ""
        mult = 1
        while len(digits) < 9:
            digits += str(i * mult)
            mult += 1
        if sorted(digits) == list("123456789"):
            best = max(best, int(digits))
    return best

    
if __name__ == "__main__":
    print(solve())