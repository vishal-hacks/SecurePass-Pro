import string


def check_strength(password):

    length = len(password)

    uppercase = any(c.isupper() for c in password)
    lowercase = any(c.islower() for c in password)
    numbers = any(c.isdigit() for c in password)
    symbols = any(c in string.punctuation for c in password)

    score = 0

    if length >= 8:
        score += 1

    if length >= 12:
        score += 1

    if length >= 16:
        score += 1

    if uppercase:
        score += 1

    if lowercase:
        score += 1

    if numbers:
        score += 1

    if symbols:
        score += 1

    if length < 8 or score <= 2:
        return "Weak", "#ef4444"

    elif score <= 4:
        return "Medium", "#f59e0b"

    elif score <= 6:
        return "Strong", "#22c55e"

    else:
        return "Very Strong", "#10b981"