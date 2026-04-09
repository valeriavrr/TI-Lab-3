import math

def is_prime(a: int) -> bool:
    if a < 2: return False
    if a in (2, 3): return True
    if a % 2 == 0 or a % 3 == 0: return False
    for i in range(1, int(math.sqrt(a) // 6) + 1):
        if a % (6 * i - 1) == 0 or a % (6 * i + 1) == 0:
            return False
    return True

def fast_pow(a: int, b: int, n: int) -> int:
    a1 = a % n
    z1 = b
    x = 1
    while z1 != 0:
        while z1 % 2 == 0:
            z1 //= 2
            a1 = (a1 * a1) % n
        z1 -= 1
        x = (x * a1) % n
    return x

def expanded_euclid(a: int, b: int):
    x0, x1, y0, y1 = 1, 0, 0, 1
    while b > 1:
        q = a // b
        a, b = b, a % b
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    return x1, y1