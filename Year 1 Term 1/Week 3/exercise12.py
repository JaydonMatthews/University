person1 = {"name": "Alice", "age": 25, "message": "loves programming"}  #Creating a dict
person2 = {"name": "Bob", "age": 30, "message": "enjoys AI"}  #Creating a dict
person3 = {"name": "Charlie", "age": 22, "message": "learning python"}  #Creating a dict

people = [person1, person2, person3]  #Combining all the dicts into a list

print("Person 1's message:", person1["message"],
      "\nPerson 2's message:", person2["message"],
      "\nPerson 3's message:", person3["message"])  #Displaying all their messages

person3["message"] = "completed python"  #Updating person3's message

oldest = max(person1["age"], person2["age"], person3["age"])  #Get the largest number

#If statements to check who is the oldest
if oldest == person1["age"]:
    print(person1["name"], "is the oldest")

elif oldest == person2["age"]:
    print(person2["name"], "is the oldest")

elif oldest == person3["age"]:
    print(person3["name"], "is the oldest")

else:
    print("Error")