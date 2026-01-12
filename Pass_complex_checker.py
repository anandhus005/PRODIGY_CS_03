import re

def check_password_strength(password):
    score = 0
    feedback = []

    # Length check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("❌ Password should be at least 8 characters.")

    if len(password) >= 12:
        score += 1

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("❌ Add at least 1 uppercase letter (A-Z).")

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("❌ Add at least 1 lowercase letter (a-z).")

    # Number
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("❌ Add at least 1 number (0-9).")

    # Special char
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("❌ Add at least 1 special character (!@#$...).")

    # Strength level
    if score <= 2:
        strength = "WEAK ❌"
    elif score <= 4:
        strength = "MEDIUM ⚠️"
    else:
        strength = "STRONG ✅"

    return strength, score, feedback


if __name__ == "__main__":
    print("=== PASSWORD COMPLEXITY CHECKER ===")
    pwd = input("Enter password: ")

    strength, score, fb = check_password_strength(pwd)

    print("\nPassword Strength:", strength)
    print("Score:", score, "/ 6")

    if fb:
        print("\nSuggestions:")
        for i in fb:
            print("-", i)
    else:
        print("\n✅ Excellent password!")
