import math
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
x = np.linspace(0.01, 100, 1000)  # start slightly above 0 to avoid sqrt(0)
y = np.sqrt(x)
y1 = -np.sqrt(x)
plt.plot(x, y, ':')
plt.plot(x, y1, ':')
plt.xlabel('x')
plt.ylabel('y')
plt.title('y = sqrt(x)')
plt.show()