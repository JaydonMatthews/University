import numpy as np
import matplotlib.pyplot as plt
from matplotlib import mpl

mpl.rcParams['font.size'] = 14

x = np.linspace(0, 1e10, 10000)
y_num = x + 1
y_den = x + 1e6
y = y_num/y_den
plt.plot(x, y_num, 'b-')
plt.plot(x, y_den, 'r--')
plt.plot(x, y, 'g--')

plt.legend([r'$x+1$', r'$x+10^6$', r'$\frac{x+1}{x+10^6}$'])

plt.xlabel('x')
plt.ylabel('y')