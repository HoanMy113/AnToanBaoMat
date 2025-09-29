text = "NguyenHoanMy"
k = 33 % 26
cipher = ""

for c in text:
    if c.isalpha():
        base = 'A' if c.isupper() else 'a'
        cipher += chr((ord(c) - ord(base) + k) % 26 + ord(base))
    else:
        cipher += c

print(cipher)