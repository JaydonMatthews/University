def are_anagrams(word1, word2):

    sorted_word1 = sorted(word1.lower())

    sorted_word2 = sorted(word2.lower())

    if sorted_word1 == sorted_word2:
        return True
    
    else:
        return False


word1 = str(input("Please input your first word: "))

word2 = str(input("Please input your second word: "))

are_anagrams = are_anagrams(word1, word2)

print("Are anagrams?", are_anagrams)