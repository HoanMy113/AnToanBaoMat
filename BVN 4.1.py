# Ceasar Cipher - Mã hóa và Giải mã
# k = STT
# Plaintext = TenCuaBan

import string

def ceasar(text, k, mode="encrypt"):
    abc = string.ascii_lowercase
    result = ""
    for ch in text:
        if ch.isalpha():
            i = abc.index(ch.lower())
            if mode == "encrypt":
                m = abc[(i + k) % 26]
            else:
                m = abc[(i - k) % 26]
            result += m.upper() if ch.isupper() else m
        else:
            result += ch
    return result

# Thông tin đề bài
k = 33   # STT
plaintext = "NguyenHoanMy"

# Mã hóa
cipher = ceasar(plaintext, k, "encrypt")
print("Plaintext:", plaintext)
print("Ciphertext:", cipher)

# Giải mã
giaiMa = ceasar(cipher, k, "decrypt")
print("Giải mã:", giaiMa)