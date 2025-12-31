well = 30

day = 1

while well != 0:

    print("Day", day)
    print("Current height:", well, "m")
    day += 1
    well -= 3 - 2

print("Escaped on day:", day)