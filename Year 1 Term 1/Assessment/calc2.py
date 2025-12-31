# Main function that contains the calculator process
def calculator(num1, num2, operator):

    try:
        float(num1)
        float(num2)

    except ValueError:
        print("Please make sure your first and second numbers are both integers!")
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
    


# Passes the variables into the function
calculator = calculator(1, 3, "+")

# Outputting the result
print(f"Answer = {calculator}")