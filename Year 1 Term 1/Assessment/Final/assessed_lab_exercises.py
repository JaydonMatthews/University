# Main function that contains the calculator process
def calculator(num1, num2, operator):

    """
        This functions purpose is to allow the user to perform arithmetic or
        comparative operations.
    """

    # Makes sure the 2 inputs are numbers
    try:
        num1 = float(num1)
        num2 = float(num2)

    # Runs if the inputs are not numbers
    except ValueError:
        # Tells the user the problem/error
        print("Please make sure your first and second numbers are both integers!")
        # Stops the rest of the code from running to avoid errors
        exit()

    # If the operator entered is not valid
    if operator not in ("+", "-", "/", "*", "%", ">", ">=", "<", "<="):
        print("Invalid Operator!")

    # Runs if the operator entered is +
    elif operator == "+":
        print(f"{num1} {operator} {num2}")
        # Saves the answer
        answer = num1 + num2
        return answer
    
    # Runs if the operator entered is -
    elif operator == "-":
        print(f"{num1} {operator} {num2}")
        answer = num1 - num2
        return answer

    # Runs if the operator entered is *
    elif operator == "*":
        print(f"{num1} {operator} {num2}")
        # Saves the answer
        answer = num1 * num2
        return answer

    # Runs if the operator entered is /
    elif operator == "/":
        print(f"{num1} {operator} {num2}")
        # Stops the code from giving an error
        if num2 == 0:
            # Warns the user about division with 0
            print("Cannot divide by 0!")
            # Stops the code
            exit()
        # Saves the answer
        answer = num1 / num2
        return answer

    # Runs if the operator entered is %
    elif operator == "%":
        print(f"{num1} {operator} {num2}")
        # Saves the answer
        answer = num1 % num2
        return answer

    # Runs if the operator entered is >
    elif operator == ">":
        print(f"{num1} {operator} {num2}")
        # Saves the answer
        answer = num1 > num2
        return answer

    # Runs if the operator entered is >=
    elif operator == ">=":
        print(f"{num1} {operator} {num2}")
        # Saves the answer
        answer = num1 >= num2
        return answer  

    # Runs if the operator entered is <
    elif operator == "<":
        print(f"{num1} {operator} {num2}")
        # Saves the answer
        answer = num1 < num2
        return answer

    # Runs if the operator entered is <=
    elif operator == "<=":
        print(f"{num1} {operator} {num2}")
        # Saves the answer
        answer = num1 <= num2
        return answer

# Main function that contains the max_of_three process
def max_of_three(num1, num2, num3):

    """
        This functions purpose is to determine which of the 3 number is the largest.
    """

    # Works out if num1 is the largest 
    if num1 >= num2 and num1 >= num3:
        # Saves the answer
        answer = num1
        return num1

    # Works out if num3 is the largest 
    elif num2 >= num1 and num2 >= num3:
        # Saves the answer
        answer = num2
        return num2

    # nmu3 must be the largest as it is bigger than the other 2 
    else:
        # Saves the answer
        answer = num3
        return num3

# Main function that contains the winning_numbers process
def winning_numbers(winning_list, guessed_list):

    """
        This functions purpose is to check how many of the numbers witin
        the guessed_list are in the winning_list and give a score based upon
        the final result.
    """

    # Assigns prize 
    prize = 0

    # Checks if any of the guessed list items are in the winning list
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

# Main function that contains the sum_of_evens process
def sum_of_evens(min_num, max_num):

    """
        This functions purpose is to find the sum of all the even numbers
        between 2 numbers the user has chosen.
    """

    # Assigns the total to 0
    total = 0

    # Loops through the range of the numbers
    for i in range(min_num, max_num + 1):
        # Increases the total for all the even nubmers found
        if i % 2 == 0:
            total += i

    # Saves the answer
    return total

# Main function that contains the calculate_average process
def calculate_average(num_list):

    """
        This functions purpose is to find the average of a list of numbers.
    """

    # The list total
    total = 0

    # The list length
    length = 0

    # A loop for finding out the total and length of the list by using a for loop
    for i in num_list:
        total += i
        length += 1
        
    # Getting the average of all the data within the list
    average = total / length

    # Saves the answer
    return average

# Main function that contains the calculate_weekly_pay process
def calculate_weekly_pay(hours):

    """
        This functions purpose is to calculate the amount of pay based upon the
        hours worked.
    """

    # Checks if the hours worked is less than or equal to 35
    if hours <= 35:
        pay = hours * 12

    # Checks if the hours worked is greater than or equal to 35
    elif hours > 35:
        extra_hours = hours - 35

        # Working out the total pay for noraml and bonus hours
        pay = (35 * 12) + (extra_hours * 18)

    # Saves the answer
    return pay

# Main function that contains the is_prime process
def is_prime(num):

    """
        This functions purpose is to check whether the inputted number is prime or not.
    """

    # Counter for the number of decimal-less divisions
    counter = 0

    # Gets a list of number up to the entered number
    num_list = list(range(1, num + 1))

    # Checks for 0 and 1
    if num < 2:
        return False

    # A for loop to check if the number selected can be divided by more than just itself and 1
    for i in num_list:
        if num % i == 0:

            # Adds 1 everytime the number is divided and there is no decimal
            counter += 1

        # For numbers that can be divided 
        if counter > 2:
            # Saves the answerby more than 1 and themselves
            return False
    
    # Saves the answer
    return True

# Main function that contains the are_anagrams process
def are_anagrams(word1, word2):

    """
        This functions purpose is to check whether the 2 words/inputs are anagrams.
    """

    # Order the first word into alphabetical order
    sorted_word1 = sorted(word1.lower())

    # Order the second word into alphabetical order
    sorted_word2 = sorted(word2.lower())

    # Comparingt the two lists to see if they are identical
    if sorted_word1 == sorted_word2:
        # Saves the answer
        return True
    
    # If they aren't the same
    else:
        # Saves the answer
        return False
    
# Main function that contains the count_vowels process
def count_vowels(text):

    """
        This functions purpose is to count the amount of vowels within a word.
    """

    # A list of all vowels
    vowels = ["a", "e", "i", "o", "u"]

    # Tracker for the number of vowels
    i = 0

    # Loops through the characters in the word
    for char in text:

        # Checking if the current character is a vowel
        if char.lower() in vowels:
            i += 1

    # Saves the answer
    return i

# Main function that contains the sort_list process
def sort_list(num_list):

    """
        This functions purpose is to sort a list of numbers into ascending order.
    """

    # Looping through the length of the list
    for i in range(len(num_list)):
        # Looping through the length of the length of the list
        for x in range(len(num_list) - 1):
           # Checking if the number on the left is larger than the number on the right
           if num_list[x] > num_list[x + 1]:
               # Swaps the positions of the number on the right with the number on the left
               num_list[x], num_list[x + 1] = num_list[x + 1], num_list[x]

    # Saves the answer
    return num_list

# Main function that contains the sum_of_digits process
def sum_of_digits(num):

    """
        This functions purpose is to add up all the digits entered.
    """

    # Sets the total
    total = 0

    # So it can be looped through
    num = str(num)

    # Loops through all the numbers
    for i in num:
        # Adds all the numbers up and adds them to the total
        total += int(i)
    
    # Saves the answer
    return total

# Main function that contains the is_palindrome process
def is_palindrome(word):

    """
        This functions purpose is to flip the inputted string to find out whether 
        or not it is a palindrome (a phrase that reads the same forwards and backwards)
    """

    word = word.lower()

    # An empty string to be added to later
    empty = ''

    # Used to help reverse the word
    index = 1

    # Loops through all the letters in the word
    for letter in word:
        # Finds the negative index of the word
        empty += word[-index]
        # Increases the index
        index += 1

    # Checks if the original word is the same as the flipped word (empty)
    if word == empty:
        # Saves the answer
        return True

    # Runs if the flipped word is not the same as the original
    else:
        # Saves the answer
        return False
    
# Main function that contains the password_strength process
def password_strength(password):

    """
        This functions purpose is to test the entered passwords strength
        and output a string based upon its strength.
    """

    # Loops through the password
    for i in range(len(password)):
        # Checks if the password contains one of the chosen special characters
        if password[i] in ["@", "$", "£"]:
            # If it does
            contains_special_char = True
            break
        
        # If it doesn't
        else:
            contains_special_char = False

    # If statement to check if the password is in the Weak catergory
    if len(password) < 6 or not contains_special_char or password.islower():
        # Saves the answer
        return "Weak"

    # If statement to check if the password is in the Medium catergory
    elif 6 <= len(password) <= 10 and contains_special_char and not password.islower():
        # Saves the answer
        return "Medium"
    
    # If statement to check if the password is in the Strong catergory
    elif len(password) > 10 and contains_special_char and not password.islower():
        # Saves the answer
        return "Strong"
    
# Main function that contains the letter_grade process
def letter_grade(data_input):

    """
        This functions purpose is to get a letter grade based upon
        the users score and credits.
    """

    numerator = 0

    denominator = 0

    for i in range(len(data_input)):

        for subject in data_input:
            numerator += subject["score"] * subject["credits"]
    
            denominator += subject["credits"]
    
        average = numerator / denominator
    
    if average < 50:
        # Saves the answer
        return (average, "Grade F")

    elif 50 <= average <= 60:
        # Saves the answer
        return (average, "Grade D")
    
    elif 60 <= average <= 70:
        # Saves the answer
        return (average, "Grade C")

    elif 70 <= average <= 90:
        # Saves the answer
        return (average, "Grade B")

    elif average >= 90:
        # Saves the answer
        return (average, "Grade A")
    
# Main function that contains the maximum_gap process
def maximum_gap(list1, list2):

    """
        This functions purpose is to find the largest possible gap from two
        list of numbers.
    """

    # Creating the gaps
    gap1 = max(list1) - min(list2)
    gap2 = max(list2) - min(list1)

    # Figures out what combination has the biggest gap
    if gap1 >= gap2:
        # Saves the answer
        return gap1
    
    else:
        # Saves the answer
        return gap2
    
# Main function that contains the cipher_text process
def cipher_text(text, key):

    """
        This functions purpose is to decrypt the string.
    """

    # An empty string for the answer to be inserted into
    answer = ""

    # Loops through all the characters in the string
    for char in text:

        # Convert the character into ASCII code
        value = ord(char)

        # Subtract the key from the ASCII code
        shifted = value - key

        # Take the remainder
        shifted = shifted % 256 

        # Convert the result back to a character
        new_value = chr(shifted)

        # Combine the characters into one string
        answer += new_value

    # Saves the answer
    return answer

# Main function that contains the net_annual_income process
def net_annual_income(gross_salary):

    """
        This functions purpose is to calculate the net income after UK income tax.
    """

    # Current taxed amount
    tax = 0
    # Used for working out salaray after the tax
    net_income = gross_salary

    # Tax bracket numbers
    personal_allowance = 12570
    basic_rate_limit = 50270
    higher_rate_limit = 125140

    # Personal allowance tax bracket
    if gross_salary <= personal_allowance:
        # Saves the answer
        return net_income
    
    # Basic rate tax bracket
    elif gross_salary <= basic_rate_limit:
        # Works out the first tax bracket
        tax = (gross_salary - personal_allowance) * 0.2
        # Figures out income after tax
        net_income -= tax
        # Saves the answer
        return net_income

    # Higher rate tax bracket
    elif gross_salary <= higher_rate_limit:
        # Works out the first tax bracket
        tax = (basic_rate_limit  - personal_allowance) * 0.2
        # Works out the second tax bracket
        tax += (gross_salary - basic_rate_limit) * 0.4
        # Figures out income after tax
        net_income -= tax
        # Saves the answer
        return net_income

    # Additional rate tax bracket
    elif gross_salary > higher_rate_limit:
        # Works out the first tax bracket
        tax = (basic_rate_limit  - personal_allowance) * 0.2
        # Works out the second tax bracket
        tax += (higher_rate_limit - basic_rate_limit) * 0.4
        # Works out the third tax bracket
        tax += (gross_salary - higher_rate_limit) * 0.45
        # Figures out income after tax
        net_income -= tax
        # Saves the answer
        return net_income

# Main function that contains the my_split process
def my_split(my_str, sep):

    """
        This functions purpose is to split the string based on where the seperator
        is located and save the data in a list.
    """

    # Empty string for data to go into
    split = ""

    # Empty list for words to go into
    split_list = []

    # Adjusting for indexing
    length_str = len(my_str) - 1

    # A loop for going through all the characters in the string
    for char in my_str:
        # Once the character is the seperator the word is saved to the list
        if char == sep:
            # Adds the word to the list
            split_list.append(split)
            # Resets the empty string for more words
            split = ""

        # Adds the characters to the empty string
        else:
            split += char

    # Adds the word to the list
    split_list.append(split)

    # Saves the answer
    return split_list

# Main function that contains the longest_repetition process
def longest_repetition(word):

    """
        This functions purpose is to find the character that repeats consecutively
        the most times.
    """

    # if the word is an empty string
    if not word:
        return ("", 0)
    
    # Assigns the character with the most repetitons as the first one
    max_character = word[0]

    # Assigns the max count to 1
    max_count = 1

    # Starts the current character as the first one
    current_character = word[0]

    # Starts the counter at 1
    count = 1
    
    # Loops through the length of the word
    for i in range(1, len(word)):
        # Checks if the character selected is the same as the current character
        if word[i] == current_character:
            # Adds 1 to the counter
            count += 1

        # If not
        else:
            # Checks if the character has more than the current one
            if count > max_count:
                # Changing to the current count
                max_count = count
                # Changing to the current character
                max_character = current_character

            # Update current character
            current_character = word[i]
            # Drop count back to 1
            count = 1

    # Checks for the end result
    if count > max_count:
        # Changing to the current count
        max_count = count
        # Changing to the current character
        max_character = current_character

    # Saves the answer
    return max_character, max_count

# Main function that contains the closest_pair_under_budget process
def closest_pair_under_budget(prices, budget):

    """
        This functions purpose is to find the price of a pair of items that
        is closest to the budget (without exceeding it).
    """

    # Empty list for the combinations of 2 items prices
    pair_prices = []

    # Empty list for the items that are put together matching the pair_price indexing
    item_pairs = []

    # Empty list for only the prices 1000 and below
    new_prices = []

    # Empty list for the items that are put together matching the new_prices indexing
    new_items = []

    # Empty list for getting the 2 highest prices
    highest_price = []

    # Empty list for the items that are put together matching the highest_items indexing
    highest_items = ""

    split = ""

    split_list = []

    # Loops through the length of the list
    for i in range(len(prices)):
        # Loops through the length of the list and increases i by 1
        for item in range(i + 1, len(prices)):
            # Gets the price for an item + the one after it and repeat for all possible combinations
            price = prices[i][1] + prices[item][1]
            # Gets the items related to the price and pairs them
            items =  prices[i][0] + "," + prices[item][0]
            # Adding the total price to the list
            pair_prices.append(price)
            # Adding the paired items to the list
            item_pairs.append(items)

    # A loop to get all the prices 1000 and below and the items related to those prices
    for price, item in zip(pair_prices, item_pairs):
        # Only saves the price and items if the price is 1000 or less
        if price <= budget:
            # Adds price to a new list
            new_prices.append(price)
            # Adds items to a new list
            new_items.append(item)

    # If no item pair fit in the budget
    if len(new_prices) == 0:
        return None

    # Finds the highest price from new_prices and adds it to the final list
    highest_price.append(max(new_prices))
    # Gets the index of this price to match with the related item pair
    index_of_max = new_prices.index(max(new_prices))

    # Finds the item pair related to the highest price and adds it to the final list
    highest_items += new_items[index_of_max]

    # A loop for going through all the characters in the string
    for char in highest_items:
        # Once the character is the seperator the word is saved to the list
        if char == ",":
            # Adds the word to the list
            split_list.append(split)
            # Resets the empty string for more words
            split = ""

        # Adds the characters to the empty string
        else:
            split += char
    
    # Adds the word to the list
    split_list.append(split)

    return split_list
