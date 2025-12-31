# Main function that contains the winning_numbers process
def winning_numbers(num1, num2, num3):

    # The correct numbers
    winning_list = [67, 23, 46]
    prize = 0

    # The users inputs put into a list
    guessed_list = [num1, num2, num3]

    if guessed_list[0] in winning_list:
        prize += 1

    if guessed_list[1] in winning_list:
        prize += 1

    if guessed_list[2] in winning_list:
        prize += 1
        
    # Sorting out what prize the user has got
    if prize == 0:
        prize = "No"
        # Saves the answer
        return prize
    
    elif prize == 1:
        prize = "Third"
        # Saves the answer
        return prize

    elif prize == 2:
        prize = "Second"
        # Saves the answer
        return prize

    else:
        prize = "First"
        # Saves the answer
        return prize

# Letting the user input the 3 numbers they want
num1 = int(input("Please enter a number: "))
num2 = int(input("Please enter a number: "))
num3 = int(input("Please enter a number: "))

# Passes the variables into the function
winning_numbers = winning_numbers(num1, num2, num3)

# Outputting the result
print(winning_numbers)