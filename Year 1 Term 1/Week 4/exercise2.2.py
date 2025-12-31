temperature = float(input("Enter the temperature: "))

if temperature < 5:
    print("Wear a heavy coat")

elif 5 <= temperature <= 14:
    print("It is cold! Wear a jacket")

else:
    print("No jacket needed")