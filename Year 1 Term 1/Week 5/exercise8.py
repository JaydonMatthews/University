num = int(input("Please enter a positive number: "))

fact = 1

for i in range(1, num + 1):
    fact *= i
    print(fact)