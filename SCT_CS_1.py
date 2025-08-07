def caesar_cipher_encrypt(message, shift):
    encrypted = ''
    for char in message:
        if char.isalpha():
            shift_base = 65 if char.isupper() else 97
            encrypted += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            encrypted += char
    return encrypted

def caesar_cipher_decrypt(message, shift):
    return caesar_cipher_encrypt(message, -shift)

def main():
    print("Caesar Cipher Encryption & Decryption")
    choice = input("Type 'e' to encrypt or 'd' to decrypt: ").lower()

    if choice not in ['e', 'd']:
        print("Invalid choice. Exiting.")
        return

    message = input("Enter your message: ")
    try:
        shift = int(input("Enter shift value (integer): "))
    except ValueError:
        print("Shift value must be an integer. Exiting.")
        return

    if choice == 'e':
        result = caesar_cipher_encrypt(message, shift)
        print("Encrypted Message:", result)
    else:
        result = caesar_cipher_decrypt(message, shift)
        print("Decrypted Message:", result)

if __name__ == "__main__":
    main()

