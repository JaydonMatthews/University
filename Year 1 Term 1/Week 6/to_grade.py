def to_grade(average):

    if average >= 70:
        return "Distinction"
    elif average >= 60:
        return "Merit"
    elif average >= 50:
        return "Pass"
    else:
        return "Fail"


average = float(input("Enter the average score: "))

print("Grade:", to_grade(average))