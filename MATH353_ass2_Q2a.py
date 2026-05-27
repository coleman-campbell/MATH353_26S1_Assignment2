import numpy as np
import matplotlib.pyplot as plt

u = lambda x: np.sin(2*x)
du = lambda x: 2*np.cos(2*x)
x0 = 1
exact = du(x0)
hvals = np.logspace(-1, -5, 15)
a = u(x0-2*hvals)/(2*hvals)
b = - 2*u(x0-hvals)/hvals
c = 3*u(x0)/(2*hvals)
approx = a + b + c
errors = np.abs(approx - exact)
fig, ax = plt.subplots(figsize=(7,5))
ax.loglog(hvals, errors)
ax.set_ylabel('|error|')
ax.set_xlabel('h')
ax.set_title("Finite difference error for u'(1), u(x) = sin(2x)")
ax.grid()
plt.show()