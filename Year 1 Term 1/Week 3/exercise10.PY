dictionary = {"name": "John", "age": 23, "is_student": True, "sleep_late": False, "descriptive_message": "loves programming"}

print("Name:", dictionary["name"])  #Dispalying dicts name
print("Message:", dictionary["descriptive_message"])  #Displaying dicts message

dictionary["descriptive_message"] = "Enjoys AI"  #Updating the message
print("Updated message:", dictionary["descriptive_message"])  #Displayingthis upddated message

dictionary.update({"favoutite_colour": "red"})  #Adding a new element to the dict
print(dictionary)  #Displaying thr updated dict