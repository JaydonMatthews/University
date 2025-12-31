# Importing the needed libraries
import numpy as np
import matplotlib.pyplot as plt

# Group number
a = 23

# The function
def y(x):
    return np.log((x + a)/(x + a + 1)) / (x + a + 1)

# Setting up the 2 exits
x1 = np.linspace(-100, -24, 100)
x2 = np.linspace(-23, 100, 100)

# Plotting the data
plt.plot(x1, y(x1))
plt.plot(x2, y(x2))

# Entrance
plt.axvline(0, color='k', linestyle='--', label='Entrance')

# Exit 1
plt.axvline(-2*(a+1), color='r', linestyle='--', label='Exit 1')

# Exit 2
plt.axvline(2*(a+1),  color='g', linestyle='--', label='Exit 2')

# Styling and displaying the graph
plt.xlabel("x")
plt.ylabel("y(x)")
plt.grid(True)
# Displays the labels
plt.legend()
plt.title("Tunnel Coordinates")
plt.show()