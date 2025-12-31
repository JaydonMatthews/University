def calculate_average(num_list):

    total = 0

    length = 0

    for i in num_list:
        total += i
        length += 1
        
    average = total / length

    return average


num_list = []

while True:

    numbers = input("Please input a number to add to the list or done to finalise: ")

    if numbers.lower() == "done":
        break

    elif int(numbers):
        num_list.append(int(numbers))
    
calculate_average = calculate_average(num_list)

print("The average of", num_list, "is:", calculate_average)