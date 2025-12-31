def my_split(my_str, sep):

    split = ""

    split_list = []

    length_str = len(my_str) - 1

    for char in my_str:
        if char == sep:
            split_list.append(split)
            split = ""

        else:
            split += char

    split_list.append(split)

    return split_list


my_str = input("Please input a string: ")
sep = ","

my_split = my_split(my_str, sep)

print(my_split)

