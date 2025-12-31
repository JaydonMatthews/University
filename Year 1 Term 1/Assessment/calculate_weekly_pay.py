def calculate_weekly_pay(hours):

    if hours <= 35:
        pay = hours * 12

    elif hours > 35:
        extra_hours = hours - 35

        pay = (35 * 12) + (extra_hours * 18)

    return pay

hours = int(input("Input how many hours you worked this week: "))

calculate_weekly_pay = calculate_weekly_pay(hours)

print("Your weekly pay:", calculate_weekly_pay)