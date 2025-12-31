def is_prime(num):

    counter = 0

    num_list = list(range(1, num + 1))

    if num < 2:
        return False

    for i in num_list:
        if num % i == 0:

            counter += 1

        if counter > 2:
            return False

    return True

num = int(input("Please enter a positive intger: "))


is_prime = is_prime(num)

print("Is it prime?", is_prime)