def ccipher(text, step): #ccipher stands for caesar cipher ...
    encrypted_text = []

    for char in text:
        if 'A' <= char <= 'Z':
            # Shift uppercase characters
            encrypted_char = chr((ord(char) - ord('A') + step) % 26 + ord('A'))
            encrypted_text.append(encrypted_char)
        elif 'a' <= char <= 'z':
            # Shift lowercase characters
            encrypted_char = chr((ord(char) - ord('a') + step) % 26 + ord('a'))
            encrypted_text.append(encrypted_char)
        elif '0' <= char <= '9':
            # Shift numeric characters
            encrypted_char = str((int(char) + step) % 10)  # Wrap around after 9
            encrypted_text.append(encrypted_char)
        else:
            # Leave non alphabet and non numeric characters unchanged
            encrypted_text.append(char)


    return ''.join(encrypted_text)


if __name__ == "__main__":
    plain_str = input("Enter a string: ")
    step = int(input("Enter the step (shift value): "))
    encrypted_str = ccipher(plain_str, step)
    print("Encrypted string:", encrypted_str)
