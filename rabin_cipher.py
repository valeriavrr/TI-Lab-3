from math_functions import expanded_euclid, fast_pow

def encrypt(file_bytes, b, n):
    result = []
    for byte in file_bytes:
        encrypted_val = (byte * (byte + b)) % n
        result.append(encrypted_val.to_bytes(4, 'little'))
    return b"".join(result)

def decrypt(file_bytes: bytes, b: int, n: int, p: int, q: int) -> bytes:
    result = bytearray()
    for i in range(0, len(file_bytes), 4):
        val = int.from_bytes(file_bytes[i:i + 4], 'little')
        d = (b * b + 4 * val) % n

        mP = fast_pow(d, (p + 1) // 4, p)
        mQ = fast_pow(d, (q + 1) // 4, q)
        yp, yq = expanded_euclid(p, q)

        roots = []
        d1 = (yp * p * mQ + yq * q * mP) % n
        roots.append(d1)
        roots.append(n - d1)
        d3 = (yp * p * mQ - yq * q * mP) % n
        roots.append(d3)
        roots.append(n - d3)

        found = False
        for di in roots:
            if (di - b) % 2 == 0:
                m = ((-b + di) // 2) % n
            else:
                m = ((-b + n + di) // 2) % n
            m = (m + n) % n
            if 0 <= m <= 255:
               result.append(m)
               found = True
               break
        if not found: return b""
    return bytes(result)