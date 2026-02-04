# utils.py

def validate_grade(score):
    """
    Validates that the score is a number between 0 and 100.
    Returns float if valid, otherwise raises ValueError.
    """
    try:
        score = float(score)
        if 0 <= score <= 100:
            return score
        else:
            raise ValueError("Grade must be between 0 and 100.")
    except ValueError:
        raise ValueError("Invalid input. Enter a numeric value between 0 and 100.")


def calculate_average(grades):
    """
    Returns the average of a list of grades.
    """
    return sum(grades) / len(grades)


def assign_letter_grade(avg):
    """
    Assigns a letter grade based on average score.
    """
    if avg >= 90:
        return 'A'
    elif avg >= 80:
        return 'B'
    elif avg >= 70:
        return 'C'
    elif avg >= 60:
        return 'D'
    else:
        return 'F'


def find_class_extremes(students):
    """
    Finds student(s) with highest and lowest averages.
    Returns (highest_student, highest_avg, lowest_student, lowest_avg)
    """
    averages = {}

    for name, grades in students.items():
        averages[name] = calculate_average(grades)

    highest_student = max(averages, key=averages.get)
    lowest_student = min(averages, key=averages.get)

    return (
        highest_student,
        averages[highest_student],
        lowest_student,
        averages[lowest_student]
    )
