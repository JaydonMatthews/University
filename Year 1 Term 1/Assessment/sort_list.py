def sort_list(num_list):

    for i in range(len(num_list)):
        for x in range(len(num_list) - 1):
           if num_list[x] > num_list[x + 1]:
               num_list[x], num_list[x + 1] = num_list[x + 1], num_list[x]

    return num_list
               
num_list = []

while True:

    numbers = input("Please input a number to add to the list or done to finalise: ")

    if numbers.lower() == "done":
        break

    elif int(numbers):
        num_list.append(int(numbers))

sort_list = sort_list(num_list)

print("Ordered list:", sort_list)