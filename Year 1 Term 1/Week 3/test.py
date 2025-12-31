workshop1 = ["Alice", "Bob", "Charlie"] #First set
workshop2 = ["Bob", "Diana", "Eve"] #Second set

# Convert lists to sets and find common students
shared_students = set(workshop1) & set(workshop2)

for student in shared_students:
    print(student)