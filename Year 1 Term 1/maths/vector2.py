import numpy as np
import matplotlib.pyplot as plt

u = np.array([2, -2])
v = np.array([4, 4])

plt.axhline(0)
plt.axvline(0)

plt.quiver(0, 0, u[0], u[1], angles='xy', scale_units='xy', scale=1, label='u')
plt.quiver(0, 0, v[0], v[1], angles='xy', scale_units='xy', scale=1, label='v')

plt.text(u[0], u[1], '  u')
plt.text(v[0], v[1], '  v')

plt.xlim(-5, 6)
plt.ylim(-5, 6)
plt.grid(True)
plt.gca().set_aspect('equal', adjustable='box')
plt.show()
