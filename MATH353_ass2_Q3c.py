import numpy as np
import matplotlib.pyplot as plt

N = 100
h = 1/N
def D(x):
    return (x**2/2 + 1)**3/6
def D_prime(x):
    return x*(x**2/2 + 1)**2/2

x = np.linspace(0,1,N+1)

def a(j):
    return (D_prime(x[j])/(2*h)-D(x[j])/h**2)
    
def b(j):
    return (2*D(x[j])/h**2)

def c(j):
    return (-D_prime(x[j])/(2*h)-D(x[j])/h**2)

A = np.zeros((N-1,N-1))
rhs = x[1:N].copy()
rhs[0] -= a(1)
rhs[-1] -= c(N-1)
for k in range(N-1):
    j = k + 1
    A[k,k] = b(j)
    if k > 0:
        A[k,k-1] = a(j)
    if k < N-2:
        A[k,k+1] = c(j)

p_internal = np.linalg.solve(A,rhs)
p = np.concatenate([[1],p_internal,[1]])

fig, ax = plt.subplots(figsize=(7,5))
ax.plot(x, p)
ax.set_xlabel('x')
ax.set_ylabel('p(x)')
ax.set_title(r'Pressure distribution for surface $s(x) = \frac{x^2}{2}+1$')
ax.grid()
plt.show()
