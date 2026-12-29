# ==========================================
# Project   : SecurePass Pro
# Module    : Password Generator
# Developer : Vishal Rakhonde
# ==========================================

import string
import secrets

from config import DEFAULT_LENGTH, MIN_LENGTH, MAX_LENGTH


def generate_password(
    length=DEFAULT_LENGTH,
    uppercase=True,
    lowercase=True,
    numbers=True,
    symbols=True
):

    # Validate password length
    if not MIN_LENGTH <= length <= MAX_LENGTH:
        raise ValueError(
            f"Password length must be between "
            f"{MIN_LENGTH} and {MAX_LENGTH}."
        )

    character_groups = []

    # Add selected character groups
    if uppercase:
        character_groups.append(string.ascii_uppercase)

    if lowercase:
        character_groups.append(string.ascii_lowercase)

    if numbers:
        character_groups.append(string.digits)

    if symbols:
        character_groups.append(string.punctuation)

    # Check character selection
    if not character_groups:
        raise ValueError(
            "Please select at least one character type."
        )

    # Combine all selected characters
    characters = "".join(character_groups)

    # Include one character from each selected group
    password = [
        secrets.choice(group)
        for group in character_groups
    ]

    # Generate remaining characters
    remaining_length = length - len(password)

    for _ in range(remaining_length):
        password.append(secrets.choice(characters))

    # Securely shuffle password characters
    secrets.SystemRandom().shuffle(password)

    # Convert list into string
    return "".join(password)

def generate_multiple_passwords(
    count=1,
    length=DEFAULT_LENGTH,
    uppercase=True,
    lowercase=True,
    numbers=True,
    symbols=True
):

    if not 1 <= count <= 20:
        raise ValueError(
            "Password count must be between 1 and 20."
        )

    return [
        generate_password(
            length,
            uppercase,
            lowercase,
            numbers,
            symbols
        )
        for _ in range(count)
    ]

# Test password generator
if __name__ == "__main__":

    password = generate_password(
        length=16,
        uppercase=True,
        lowercase=True,
        numbers=True,
        symbols=True
    )

    print("Generated Password:", password)
    print("Password Length:", len(password))