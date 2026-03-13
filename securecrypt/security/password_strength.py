import re

def check_strength(password):

    score = 0

    if len(password) >= 8:
        score += 1

    if re.search("[A-Z]",password):
        score += 1

    if re.search("[0-9]",password):
        score += 1

    if re.search("[@#$%^&*!]",password):
        score += 1

    levels = ["Weak","Medium","Strong","Very Strong"]

    return levels[score-1] if score > 0 else "Weak"