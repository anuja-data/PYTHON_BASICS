def calculate_grade(marks):
    if marks >= 75:
        return "A"
    elif marks >= 50:
        return "B"
    elif marks >= 35:
        return "C"
    else:
        return "Fail"