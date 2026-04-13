import re

def check_password(password):
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Minimum 8 characters required")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add at least one number")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add at least one special character")

    return score, feedback


password = input("Enter password: ")
score, feedback = check_password(password)

print("\n--- Password Analysis ---")

if score <= 2:
    strength = "WEAK"
elif score <= 4:
    strength = "MEDIUM"
else:
    strength = "STRONG"

print(f"Strength: {strength}")
print(f"Score: {score}/5")

if feedback:
    print("\nRecommendations:")
    for f in feedback:
        print(f"- {f}")
else:
    print("\nExcellent password")
