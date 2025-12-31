def is_palindrome(word):
    empty = ''

    index = 1

    for letter in word:
        empty += word[-index]
        index += 1

    if word == empty:
        return True, empty

    else:
        return False, empty


word = input("Please enter a word: ")

is_palindrome = is_palindrome(word.lower())

print("Original word:", word, "\nReversed word:", is_palindrome[1])
print("Result:", is_palindrome[0])

