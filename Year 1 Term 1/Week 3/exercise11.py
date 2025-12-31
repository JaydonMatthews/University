#Create
car_details = {"car_brand": "Mazda", "car_model": "Mx5"}  #creating the dict

#Print
print(car_details)  #Displaying the dict

#Access
brand = car_details["car_brand"]  #Getting the value associated with that key
print(brand)  #Displaying the value

#Print
print(car_details)  #Displaying the dict

#Update
car_details["car_model"] = "Mx6"  #Updating a value

#Print
print(car_details)  #Displaying the dict

#Add
car_details.update({"colour": "black"})  #Adding a new key-value pair

#Print
print(car_details)  #Displaying the dict

#Remove
del car_details["colour"]  #Deleting a specific item in the dict
print(car_details)  #Displaying the dict