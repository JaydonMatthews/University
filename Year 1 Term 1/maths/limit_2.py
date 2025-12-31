import numpy as np
import matplotlib.pyplot as plt

a = 23
x = np.linspace(-21.95,-23, 1000)

left_equation = a + (x + a)**100 * np.exp(-1/(x+a)**2)

plt.plot(x, left_equation, 'g:')

right_equation = (np.exp(x+a)) / (x+a*np.exp(x+a))

plt.plot(x, right_equation, 'r:')
plt.show()