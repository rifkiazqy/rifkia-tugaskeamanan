# =====================================
# IMPLEMENTASI RSA DARI AWAL (PYTHON)
# TANPA LIBRARY ENKRIPSI
# =====================================

# -----------------------------
# FUNGSI MATEMATIKA DASAR
# -----------------------------

# Euclidean Algorithm (GCD)
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# Extended Euclidean Algorithm
def extended_gcd(a, b):
    if a == 0:
        return b, 0, 1
    gcd_val, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd_val, x, y

# Modular Inverse
def mod_inverse(e, phi):
    gcd_val, x, y = extended_gcd(e, phi)
    if gcd_val != 1:
        raise Exception("Modular inverse tidak ada!")
    return x % phi


# -----------------------------
# KEY GENERATION
# -----------------------------

print("=== KEY GENERATION ===")

p = 61
q = 53

print("p =", p)
print("q =", q)

n = p * q
print("n = p × q =", n)

phi = (p - 1) * (q - 1)
print("phi(n) =", phi)

e = 17
print("e =", e)

if gcd(e, phi) != 1:
    raise Exception("e tidak relatif prima dengan phi")

d = mod_inverse(e, phi)
print("d =", d)

print("\nPublic Key  =", (e, n))
print("Private Key =", (d, n))


# -----------------------------
# ENKRIPSI
# -----------------------------

def encrypt(plaintext, e, n):
    ciphertext = []
    print("\n=== ENKRIPSI ===")
    for char in plaintext:
        m = ord(char)
        c = pow(m, e, n)
        print(f"{char} -> ASCII {m} -> Cipher {c}")
        ciphertext.append(c)
    return ciphertext


# -----------------------------
# DEKRIPSI
# -----------------------------

def decrypt(ciphertext, d, n):
    plaintext = ""
    print("\n=== DEKRIPSI ===")
    for c in ciphertext:
        m = pow(c, d, n)
        print(f"{c} -> ASCII {m} -> Karakter {chr(m)}")
        plaintext += chr(m)
    return plaintext


# -----------------------------
# PROGRAM UTAMA
# -----------------------------

plaintext = input("\nMasukkan plaintext: ")

ciphertext = encrypt(plaintext, e, n)
print("\nCiphertext:", ciphertext)

hasil = decrypt(ciphertext, d, n)
print("\nHasil Dekripsi:", hasil)