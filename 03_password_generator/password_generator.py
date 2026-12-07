import secrets
import string
import random

def generate_password(length):
    if length < 4:
        return "Password length should be at least 4."

    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    password = [
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(digits),
        secrets.choice(symbols)
    ]

    all_characters = lowercase + uppercase + digits + symbols

    for _ in range(length - 4):
        password.append(secrets.choice(all_characters))

    random.shuffle(password)

    return "".join(password)


def main():
    print("===== Random Password Generator =====")

    while True:
        try:
            length = int(input("Enter password length: "))

            if length < 4:
                print("Please enter a length of at least 4.")
                continue

            password = generate_password(length)

            print("\nGenerated Password:")
            print(password)
            break

        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    main()