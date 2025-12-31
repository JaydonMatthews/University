age = int(input("Please enter your age: "))
profession = input("Please enter your profession: ")

if age < 18:
    print("Not Eligible")

elif age >= 18 and profession.lower() == "engineer" :
    print("You are eligible for the Research Pass")

elif age >= 18 and profession.lower() == "visitor" :
    print("You are eligible for the Day Pass")

else:
    print("Not Eligible")