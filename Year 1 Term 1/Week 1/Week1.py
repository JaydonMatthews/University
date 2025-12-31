import random
import matplotlib.pyplot as plt

a = [2, 3, 4, 5, 6, 7]

value = 0
i = 0

for i in range(len(a)):
    value += a[i]

print(value)


while i < len(a):
    print(i)
    value += a[i]
    i += 1
    print(value)
    
ran_list = random.sample(range(1, 100), 5)
print(ran_list)

for i in range(len(ran_list)):
    value += ran_list[i]

plt.plot(ran_list, marker = '*', label="labels")
plt.legend()
plt.show()

print(value)
