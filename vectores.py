import numpy as np
import matplotlib.pyplot as plt

# Vectores
v = np.array([3, 4])
w = np.array([1, -2])

# Escalares
c = 2
d = 3

# Combinación lineal
linear_combination = c*v + d*w

# Dibujar vectores
origin = np.array([0, 0])  # origen para todos los vectores

plt.figure()
plt.quiver(*origin, *v, angles='xy', scale_units='xy', scale=1, color='blue', label='v')
plt.quiver(*origin, *w, angles='xy', scale_units='xy', scale=1, color='green', label='w')
plt.quiver(*origin, *linear_combination, angles='xy', scale_units='xy', scale=1, color='red', label='2v+3w')

plt.xlim(-1, 12)
plt.ylim(-5, 12)
plt.grid()
plt.legend()
plt.title("Visualización de vectores y su combinación lineal")
plt.xlabel("X")
plt.ylabel("Y")
plt.show()
