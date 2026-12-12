def get_grade(score):
    if score < 0 or score > 100:
        return "Yanlış bal"
    elif score >= 91:
        return "A"
    elif score >= 81:
        return "B"
    elif score >= 71:
        return "C"
    elif score >= 61:
        return "D"
    elif score >= 51:
        return "E"
    else:
        return "F"