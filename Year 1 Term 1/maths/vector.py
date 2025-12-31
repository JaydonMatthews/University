import numpy as np
import matplotlib.pyplot as plt

u = np.array([4, 2])
v = np.array([-1, 0])
w = v - u   # [-5, -2]

# Draw axes
plt.axhline(0)
plt.axvline(0)

# Plot vectors from origin
plt.quiver(0, 0, u[0], u[1], angles='xy', scale_units='xy', scale=1)
plt.quiver(0, 0, v[0], v[1], angles='xy', scale_units='xy', scale=1)
plt.quiver(0, 0, w[0], w[1], angles='xy', scale_units='xy', scale=1)

# Labels for tips of vectors
plt.text(u[0], u[1], '  u')
plt.text(v[0], v[1], '  v')
plt.text(w[0], w[1], '  w')

plt.xlim(-6, 5)
plt.ylim(-3, 3)
plt.gca().set_aspect('equal', adjustable='box')
plt.grid(True)
plt.show()