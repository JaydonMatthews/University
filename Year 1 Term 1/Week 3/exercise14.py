numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]  #Numbers list
letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]  #Letters list

number_to_letters = dict(zip(numbers, letters))  #Joining the 2 into a dict
print(number_to_letters)  #Displaying the new dict

print(number_to_letters[2], number_to_letters[0], number_to_letters[5], number_to_letters[4])