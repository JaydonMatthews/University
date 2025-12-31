num = int(input("Please enter a number: "))

first_num = str(num)[0]

if first_num == "-":
    first_num = str(num)[1]

print(first_num)