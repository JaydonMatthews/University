import pytest
from assessed_lab_exercises import *

pytest.main()

def test_calculator():
    # Addition 
    assert calculator(1, 0, "+") == 1
    assert calculator(1, -1, "+") == 0

    # Subtraction
    assert calculator(2, 1, "-") == 1
    assert calculator(2, -1, "-") == 3

    # Multiplication
    assert calculator(5, 2, "*") == 10
    assert calculator(5, -2, "*") == -10

    # Division
    assert calculator(10, 2, "/") == 5
    assert calculator(10, -2, "/") == -5

    # Modulous
    assert calculator(16, 2, "%") == 0
    assert calculator(16, -2, "%") == 0

    # Greater than
    assert calculator(100, 2, ">") == True
    assert calculator(2, 100, ">") == False

    # Greater than or equal to
    assert calculator(9, 9, ">=") == True
    assert calculator(9, 10, ">=") == False

    # Less than
    assert calculator(7, 34, "<") == True
    assert calculator(34, 7, "<") == False

    # Less than or equal to
    assert calculator(3, 3, "<=") == True
    assert calculator(4, 3, "<=") == False


def test_max_of_three():

    # Test for positives
    assert max_of_three(1, 2, 3) == 3
    assert max_of_three(99, 54, 27) == 99

    # Tests for negatives
    assert max_of_three(-1, -90, -23) == -1
    assert max_of_three(-1, -90, 23) == 23

    # Tests for decimals
    assert max_of_three(1.8, 2.2, 3.9) == 3.9
    assert max_of_three(1.8, 1.2, 1.4) == 1.8


def test_winning_numbers():

    # Tests for all possible outputs
    assert winning_numbers([2, 76, 32], [7, 33, 8]) == "No"
    assert winning_numbers([3, 79, 22], [42, 3, 81]) == "Third"
    assert winning_numbers([1, 6, 32], [7, 32, 1]) == "Second"
    assert winning_numbers([99, 7, 54], [7, 99, 54]) == "First"
    

def test_sum_of_evens():

    # Tests for positives
    assert sum_of_evens(1, 10) == 30
    assert sum_of_evens(4, 30) == 238

    # Tests for negatives
    assert sum_of_evens(-10, 100) == 2520
    assert sum_of_evens(10, 1) == 0


def test_calculate_average():

    # Tests for positives
    assert calculate_average([1, 2, 3, 4, 5]) == 3
    assert calculate_average([65, 23, 87, 3, 12]) == 38

    # Tests for negatives
    assert calculate_average([1, 2, 3, -4, 5]) == 1.4
    assert calculate_average([-84, -12, -1, -32, -76]) == -41

    # Tests for decimals
    assert calculate_average([32.5, 71.1, 3.6, 31.1, 44.4]) == 36.54
    assert calculate_average([-2.5, -7.1, -37.9, -1.1, -42.4]) == -18.2


def test_calculate_weekly():

    # Tests less than 35 hours
    assert calculate_weekly_pay(30) == 360
    assert calculate_weekly_pay(10) == 120

    # Tests more than 35 hours
    assert calculate_weekly_pay(36) == 438
    assert calculate_weekly_pay(40) == 510


def test_is_prime():

    # Tests with non-prime numbers
    assert is_prime(21) == False
    assert is_prime(1) == False

    # Tests with prime numbers
    assert is_prime(5) == True
    assert is_prime(7) == True


def test_are_anagrams():

    # Tests without caps
    assert are_anagrams("heart", "earth") == True
    assert are_anagrams("help", "self") == False
    assert are_anagrams("little", "litle") == False

    # Tests with caps
    assert are_anagrams("HEART", "earth") == True
    assert are_anagrams("HEART", "farm") == False


def test_count_vowels():

    # Tests using more than one word
    assert count_vowels("Hello world") == 3
    assert count_vowels("Programming is fun") == 5

    # Tests with single words
    assert count_vowels("Hello?") == 2
    assert count_vowels("World?") == 1

    # Tests with numbers
    assert count_vowels("1 2 3 4") == 0


def test_sort_list():

    # Tests for positives
    assert sort_list([5, 2, 1, 3, 4]) == [1, 2, 3, 4, 5]
    assert sort_list([65, 2, 34, 78, 23]) == [2, 23, 34, 65, 78]

    # Tests for negatives
    assert sort_list([-5, -2, 1, 3, 4]) == [-5, -2, 1, 3, 4]
    assert sort_list([65, 2, -34, -78, 23]) == [-78, -34, 2, 23, 65]
    
    # Tests for decimals
    assert sort_list([5.6, 2.7, 1.1, 3.6, 4.2]) == [1.1, 2.7, 3.6, 4.2, 5.6]
    assert sort_list([1.1, 1.2, 1.4, 1.8, 1.3]) == [1.1, 1.2, 1.3, 1.4, 1.8]


def test_sum_of_digits():

    # Test using positive integers
    assert sum_of_digits(12345) == 15
    assert sum_of_digits(1) == 1
    assert sum_of_digits(438347543357) == 56
    assert sum_of_digits(0) == 0


def test_is_palindrome():

    # Without caps
    assert is_palindrome("hello") == False
    assert is_palindrome("level") == True

    # With caps
    assert is_palindrome("LevEL") == True
    assert is_palindrome("MADAM") == True
    assert is_palindrome("HellO") == False


def test_password_strength():

    # Test for all possible outputs
    assert password_strength("abc") == "Weak"
    assert password_strength("Abc@12") == "Medium"
    assert password_strength("MyPass$2025") == "Strong"


def test_letter_grade():

    # Test for Grade F
    assert letter_grade([{"subject": "Math", "score": 30, "credits": 40},
    {"subject": "History", "score": 55, "credits": 20},
    {"subject": "English", "score": 30, "credits": 20},
    {"subject": "Science", "score": 55, "credits": 40},
    {"subject": "Art", "score": 60, "credits": 40}]) == (46.875, 'Grade F')

    # Test for Grade D
    assert letter_grade([{"subject": "Math", "score": 50, "credits": 40},
    {"subject": "History", "score": 55, "credits": 20},
    {"subject": "English", "score": 40, "credits": 20},
    {"subject": "Science", "score": 55, "credits": 40},
    {"subject": "Art", "score": 60, "credits": 40}]) == (53.125, 'Grade D')

    # Test for Grade C
    assert letter_grade([{"subject": "Math", "score": 60, "credits": 40},
    {"subject": "History", "score": 75, "credits": 20},
    {"subject": "English", "score": 45, "credits": 20},
    {"subject": "Science", "score": 55, "credits": 40},
    {"subject": "Art", "score": 70, "credits": 40}]) == (61.25, 'Grade C')

    # Test for Grade B
    assert letter_grade([{"subject": "Math", "score": 90, "credits": 40},
    {"subject": "History", "score": 75, "credits": 20},
    {"subject": "English", "score": 60, "credits": 20},
    {"subject": "Science", "score": 85, "credits": 40},
    {"subject": "Art", "score": 50, "credits": 40}]) == (73.125, 'Grade B')

    # Test for Grade A
    assert letter_grade([{"subject": "Math", "score": 90, "credits": 45},
    {"subject": "History", "score": 95, "credits": 25},
    {"subject": "English", "score": 90, "credits": 50},
    {"subject": "Science", "score": 95, "credits": 40},
    {"subject": "Art", "score": 100, "credits": 40}]) == (93.625, 'Grade A')


def test_maximum_gap():

    # Tests for positives
    assert maximum_gap([1, 2, 3], [4, 5, 6]) == 5
    assert maximum_gap([13, 45, 100], [21, 65, 43]) == 79

    # Tests for negatives
    assert maximum_gap([-13, -45, -100], [-21, -65, -43]) == 79
    assert maximum_gap([12, -65, 100], [-21, -95, 23]) == 195

    # Tests for decimals
    assert maximum_gap([1.7, 2.1, 3.8], [4.3, 5.6, 6.6]) == 4.8999999999999995
    assert maximum_gap([54.2, 12.6, 90.1], [32.5, 15.7, 6.7]) == 83.39999999999999


def test_cipher_text():

    # Tests feor decrypting
    assert (cipher_text("Hdfk#huuru#|rx#pdnh#lq#surjudpplqj#lv#dq#rssruwxqlw|#wr#ehfrph#d#ehwwhu#ghyhorshu$", 3) 
            == 'Each error you make in programming is an opportunity to become a better developer!')
    assert cipher_text("Khoor", 3) == "Hello"


def test_net_annual_income():

    # Test for all tax brackets
    assert net_annual_income(12570) == 12570
    assert net_annual_income(45000) == 38514
    assert net_annual_income(60000) == 48568
    assert net_annual_income(125700) == 87960
    
    
def test_my_split():

    # Test using the seperator
    assert my_split("apple,banana,orange", ",") == ['apple', 'banana', 'orange']
    assert my_split("1,2,3,4,5,6", ",") == ['1', '2', '3', '4', '5', '6']

    # Test with single word
    assert my_split("Hello", ",") == ['Hello']
    assert my_split("World", ",") == ['World']
    assert my_split("1", ",") == ['1']


def test_longest_repetition():

    # Test letters
    assert longest_repetition("aaabbcaaa") == ("a", 3)
    assert longest_repetition("banana") == ("b", 1)
    assert longest_repetition("yoloooooooo") == ("o", 8)

    # Test numbers
    assert longest_repetition("1222211111") == ("1", 5)
    assert longest_repetition("992236532775559") == ("5", 3)


def test_closest_pair_under_budget():
    
    # Tests within the budget
    assert closest_pair_under_budget([("tv", 300), ("mobile phone", 800), ("laptop", 600)], 1000) == ['tv', 'laptop']
    assert closest_pair_under_budget([("tv", 300), ("mobile phone", 800), ("laptop", 600), ("mouse", 700)], 1000) == ['tv', 'mouse']
                                                                                                                      
    # Test out of budget
    assert closest_pair_under_budget([("tv", 900), ("mobile phone", 800), ("laptop", 600)], 1000) == None