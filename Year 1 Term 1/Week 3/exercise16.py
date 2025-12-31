numbers = [1, 2, 2, 3, 4, 3]  #List of numbers

reversed_list = []  #Empty list for the new order

for i in numbers:
    reversed_list.insert(0, i)  #Reverse the list

print("Original list:", numbers)  #Displays the original list
print("Reversed list:", reversed_list)  #Displays the reversed list

numbers.sort(reverse=True)  #Sorts the list into descending order
print(numbers)  #Displays the updated list