def calculate_fine(days_late):
    if days_late <= 0:
        return 0
    elif days_late <= 7:
        return days_late * 5
    else:
        return days_late * 10