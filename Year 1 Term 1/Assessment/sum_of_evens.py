def sum_of_evens(min_num, max_num):

    total = 0

    for i in range(min_num, max_num + 1):
        if i % 2 == 0:
            total += i

    return total

min_num = int(input("Please enter a minimum number: "))
max_num = int(input("Please enter a maximum number: "))

sum_of_evens = sum_of_evens(min_num, max_num)

print("The sum of the evens between", min_num, "and", max_num, "is:", sum_of_evens)