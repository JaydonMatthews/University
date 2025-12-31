import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

mpl.rcParams['font.size'] = 14

x = np.linspace(0.1, -23, 10000)
left = 23 + (x + 23)**100 * np.exp(-1/(x + 23)**2)
right = np.exp(x + 23)/x + 23 * np.exp(x + 23)

plt.plot(x, left, 'b-')
plt.plot(x, right, 'r--')

plt.xlabel('x')
plt.ylabel('y')

plt.show()