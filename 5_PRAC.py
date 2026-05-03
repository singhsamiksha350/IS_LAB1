from collections import Counter

#Task 1: Encryption
def encrypt(plaintext, key):
    ciphertext = ""

    for ch in plaintext:
        if ch.isalpha():  
            if ch.isupper():
                ciphertext += chr((ord(ch) - ord('A') + key) % 26 + ord('A'))
            else:
                ciphertext += chr((ord(ch) - ord('a') + key) % 26 + ord('a'))
        else:
            ciphertext += ch  

    return ciphertext


#Task 1: Decryption
def decrypt(ciphertext, key):
    plaintext = ""

    for ch in ciphertext:
        if ch.isalpha():
            if ch.isupper():
                plaintext += chr((ord(ch) - ord('A') - key) % 26 + ord('A'))
            else:
                plaintext += chr((ord(ch) - ord('a') - key) % 26 + ord('a'))
        else:
            plaintext += ch

    return plaintext


#Task 2: Brute Force Cryptanalysis
def brute_force(ciphertext):
    print("\nBrute Force Results")

    for key in range(26):  
        decrypted = decrypt(ciphertext, key)
        print(f"Key {key}: {decrypted}")


#Task 3: Frequency Analysis
def frequency_analysis(ciphertext):
    print("\nTASK 3: FREQUENCY ANALYSIS")

    # Extract only letters and convert to uppercase
    letters = [ch.upper() for ch in ciphertext if ch.isalpha()]

    if not letters:
        print("No letters found for analysis.")
        return

    # Count frequency
    freq = Counter(letters)

    print("\nLetter Frequencies:")
    for letter, count in sorted(freq.items()):
        print(f"{letter}: {count}")

    # Most frequent character
    most_common = freq.most_common(1)[0][0]
    print("\nMost Frequent Character:", most_common)

    # Assume it corresponds to 'E'
    key = (ord(most_common) - ord('E')) % 26
    print("Estimated Key (assuming 'E'):", key)

    # Decrypt using estimated key
    decrypted = decrypt(ciphertext, key)
    print("Decrypted Text (Estimated):", decrypted)


# MAIN PROGRAM
plaintext = input("Enter plaintext: ")
key = int(input("Enter key (0-25): "))

ciphertext = encrypt(plaintext, key)
decrypted_text = decrypt(ciphertext, key)

print("\nTask 1 Output")
print("Plaintext:", plaintext)
print("Ciphertext:", ciphertext)
print("Decrypted Text:", decrypted_text)

#Task 2 Execution
print("\nTASK 2: BRUTE FORCE ")
brute_force(ciphertext)

#Task 3 Execution
frequency_analysis(ciphertext)