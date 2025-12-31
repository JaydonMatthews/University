file = open('names.txt', 'w')
file.write("Alice\nBob\nCharlie\n")
file.close()

with open('names.txt', 'a') as f:
    f.write("David\nJohn\n")

with open('names.txt', 'r') as f:
    lines = f.readlines()
    print("Names: ")
    for line in lines:
        print(line)
    print("Total names:", len(line))