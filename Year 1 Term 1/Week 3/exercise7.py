workshop1 = {"Alice", "Bob", "Charlie"} #First set
workshop2 = {"Bob", "Diana", "Eve"} #Second set

both = workshop1 & workshop2
print("Attends both:", both)

atleast = workshop1 | workshop2
print("Attends atleast one:", atleast)

one = workshop1 - workshop2
print("Only attends workshop1:", one)