
# Caesar cipher attack (brute-force and frequency analysis)

def decrypt_caesar(ciphertext, shift):
    result = ""
    for char in ciphertext.upper():
        if char.isalpha():
            # Shift back by 'shift' positions
            result += chr((ord(char) - 65 - shift) % 26 + 65)
        else:
            result += char
    return result


# ----- Brute Force -----
def caesar_bruteforce(ciphertext):
    for key in range(26):
        print(f"Key = {key}: {decrypt_caesar(ciphertext, key)}")


# ----- Frequency Attack -----
def caesar_frequency(ciphertext):
    ciphertext = ''.join([c for c in ciphertext.upper() if c.isalpha()])
    freq = max(set(ciphertext), key=ciphertext.count)  # most frequent letter
    key = (ord(freq) - ord('E')) % 26  # assume it was 'E'
    print(f"Most frequent letter: {freq}")
    print(f"Estimated key: {key}")
    print("Decrypted text:", decrypt_caesar(ciphertext, key))


# Example:
cipher = "YMJ VZNHP GWTBS KTC OZRUJI TAJW YMJ QFED ITL"
print("\n--- Brute Force ---")
caesar_bruteforce(cipher)

print("\n--- Frequency Attack ---")
caesar_frequency(cipher)
