# Function for addition
def addition(num1, num2):
    print(f"{num1} + {num2}")
    answer = num1 + num2
    return answer

# Function for subtraction
def subtraction(num1, num2):
    print(f"{num1} - {num2}")
    answer = num1 - num2
    return answer

# Function for multiplication
def multiplication(num1, num2):
    print(f"{num1} * {num2}")
    answer = num1 * num2
    return answer

# Function for division
def division(num1, num2):
    print(f"{num1} / {num2}")
    answer = num1 / num2
    return answer

# Function for modulo
def modulo(num1, num2):
    print(f"{num1} % {num2}")
    answer = num1 % num2
    return answer

# Function for greater than
def greater(num1, num2):
    print(f"{num1} > {num2}")
    answer = num1 > num2
    return answer

# Function for greater than or equal to
def greater_equal(num1, num2):
    print(f"{num1} >= {num2}")
    answer = num1 >= num2
    return answer

# Function for less than
def less(num1, num2):
    print(f"{num1} < {num2}")
    answer = num1 < num2
    return answer

# Function for less than or equal to
def less_equal(num1, num2):
    print(f"{num1} <= {num2}")
    answer = num1 <= num2
    return answer

# Main function that contains the calculation process
def calculator():

    # Getting the users chosen numbers
    num1 = float(input("Enter your first number: "))
    num2 = float(input("Enter your second number: "))

    # Getting the users chosen operator
    operator = input("Enter an operator: ")

    # If the operator entered is not valid
    if operator not in ("+", "-", "/", "*", "%", ">", ">=", "<", "<="):
        print("Invalid Operator!")

    # Runs if the operator entered is +
    elif operator == "+":
        # Does the calculation using the associated function
        answer = addition(num1 ,num2)
        # Saves the answer
        return answer
    
    # Runs if the operator entered is -
    elif operator =="-":
        # Does the calculation using the associated function
        answer = subtraction(num1, num2)
        # Saves the answer
        return answer

    # Runs if the operator entered is *
    elif operator =="*":
        # Does the calculation using the associated function
        answer = multiplication(num1, num2)
        # Saves the answer
        return answer

    # Runs if the operator entered is /
    elif operator =="/":
        # Does the calculation using the associated function
        answer = division(num1, num2)
        # Saves the answer
        return answer

    # Runs if the operator entered is %
    elif operator =="%":
        # Does the calculation using the associated function
        answer = modulo(num1, num2)
        # Saves the answer
        return answer

    # Runs if the operator entered is >
    elif operator ==">":
        # Does the calculation using the associated function
        answer = greater(num1, num2)
        # Saves the answer
        return answer

    # Runs if the operator entered is >=
    elif operator ==">=":
        # Does the calculation using the associated function
        answer = greater_equal(num1, num2)
        # Saves the answer
        return answer   

    # Runs if the operator entered is <
    elif operator =="<":
        # Does the calculation using the associated function
        answer = less(num1, num2)
        # Saves the answer
        return answer

    # Runs if the operator entered is <=
    elif operator =="<=":
        # Does the calculation using the associated function
        answer = less_equal(num1, num2)
        # Saves the answer
        return answer
    
calculator = calculator()
print(calculator)