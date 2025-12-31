def maximum_gap(list1, list2):

    gap1 = max(list1) - min(list2)
    gap2 = max(list2) - min(list1)

    if gap1 >= gap2:
        return gap1
    
    else:
        return gap2


list1 = []

while True:

    numbers = input("Please input a number to add to the first list or done to finalise: ")

    if numbers.lower() == "done":
        print("First list complete!")
        print("\n")
        break

    elif int(numbers):
        list1.append(int(numbers))

list2 = []

while True:

    numbers = input("Please input a number to add to the second list or done to finalise: ")

    if numbers.lower() == "done":
        print("Second list complete!")
        print("\n")
        break

    elif int(numbers):
        list2.append(int(numbers))

maximum_gap = maximum_gap(list1, list2)

print("The maximum gap is", maximum_gap)