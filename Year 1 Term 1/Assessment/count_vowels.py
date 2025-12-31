def count_vowels(text: str):

    vowels = ["a", "e", "i", "o", "u"]

    i = 0

    for char in text:

        if char.lower() in vowels:
            i += 1

    return i

text = input("Please input some text: ")

vowels = count_vowels(text)

print("The total number of vowels in",text, "is:", vowels)