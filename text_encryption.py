def encrypt(text, shift):
    encrypted_text = ""
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            encrypted_text += chr((ord(char) - start + shift) % 26 + start)
        else:
            encrypted_text += char
    return encrypted_text


def decrypt(text, shift):
    decrypted_text = ""
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            decrypted_text += chr((ord(char) - start - shift) % 26 + start)
        else:
            decrypted_text += char
    return decrypted_text


# Main Program
print("TEXT ENCRYPTION TOOL")

choice = input("Choose (E)ncrypt or (D)ecrypt: ").upper()
message = input("Enter your message: ")
shift = int(input("Enter shift key (number): "))

if choice == 'E':
    print("Encrypted Text:", encrypt(message, shift))
elif choice == 'D':
    print("Decrypted Text:", decrypt(message, shift))
else:
    print("Invalid choice")
