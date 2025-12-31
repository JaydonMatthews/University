import random

roll1 = random.randint(1, 6)  #Generates a number between 1 and 6
print(roll1)  #Displays roll1

roll2 = random.randint(1, 6)  #Generates a number between 1 and 6
print(roll2)  #Displays roll2

roll_sum = roll1 + roll2  #The sum of both the rolls

#If statements to determine if the sum is greater 8
if roll_sum > 8:
    print("The roll sum is greater than 8.")

else:
    print("The roll sum is less than 8.")