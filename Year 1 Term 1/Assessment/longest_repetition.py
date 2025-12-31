def longest_repetiton(word):

    if not word:
        return ("", 0)
    
    max_character = word[0]

    max_count = 1

    current_character = word[0]

    count = 1
    
    for i in range(1, len(word)):
        if word[i] == current_character:
            count += 1

        else:
            if count > max_count:
                max_count = count
                max_character = current_character

            current_character = word[i]
            count = 1

    if count > max_count:
        max_count = count
        max_character = current_character

    return max_character, max_count


word = input("Please enter a string: ")

longest_repetiton = longest_repetiton(word)