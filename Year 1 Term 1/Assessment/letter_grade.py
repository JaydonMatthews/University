def letter_grade(data_input):

    numerator = 0

    denominator = 0

    for i in range(len(data_input)):

        for subject in data_input:
            numerator += subject["score"] * subject["credits"]

            denominator += subject["credits"]

        average = numerator / denominator
    
    if average < 50:
        return (average, "Grade F")

    elif 50 <= average <= 60:
        return (average, "Grade D")
    
    elif 60 <= average <= 70:
        return (average, "Grade C")

    elif 70 <= average <= 90:
        return (average, "Grade B")

    elif average >= 90:
        return (average, "Grade A")


data_input = [{"subject": "Math", "score": 90, "credits": 40},
    {"subject": "History", "score": 75, "credits": 20},
    {"subject": "English", "score": 60, "credits": 20},
    {"subject": "Science", "score": 85, "credits": 40},
    {"subject": "Art", "score": 50, "credits": 40}]

letter_grade = letter_grade(data_input)

print("Average:", f"{letter_grade[0]:.2f}", letter_grade[1] )