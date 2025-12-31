def sum_of_digits(num):
    total = 0

    for i in num:
        total += int(i)
    
    return total


num = input("Please enter a number: ")

sum_of_digits = sum_of_digits(num)

print("The total of", num, "is", sum_of_digits)
