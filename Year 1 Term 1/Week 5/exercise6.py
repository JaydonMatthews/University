num_list = list(range(2000, 3000))

for i in num_list:
    if i % 13 == 0:
        print(i)
        break

    else:
        continue