# Main function that contains the max_of_three process
def max_of_three(num1, num2, num3):

    # Works out if num1 is the largest 
    if num1 > num2 and num1 > num3:
        # Saves the answer
        answer = num1
        return num1

    # Works out if num3 is the largest 
    elif num2 > num1 and num2 > num3:
        # Saves the answer
        answer = num2
        return num2

    # nmu3 must be the largest as it is bigger than the other 2 
    else:
        # Saves the answer
        answer = num3
        return num3

# Letting the user input the 3 numbers they want
num1 = int(input("Please enter the first number: "))
num2 = int(input("Please enter the second number: "))
num3 = int(input("Please enter the third number: "))

# Passes the variables into the function
max_of_three = max_of_three(num1, num2, num3)

# Outputting the result
print(f"The largest number: {max_of_three}")