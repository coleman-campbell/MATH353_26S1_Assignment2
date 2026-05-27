import numpy as np
import matplotlib.pyplot as plt

M = 1
E = 0.98
L = 4.0

def V_eff(r):
    return (1-(2*M)/r)*(1+(L**2/r**2))

def derivatives(r, v):
    dphi = L / r**2
    dr = v
    dv = (L**2/r**3)*(1-2*M/r)-(M/r**2)*(1+L**2/r**2)
    return (dphi, dr, dv)

def forward_euler(h, tau_end):
    steps = int(tau_end/h)
    
    #intial conditions
    r = 20
    phi = 0
    v = -np.sqrt(E**2 - V_eff(r))
    
    r_vals = [r]
    phi_vals = [phi]
    for _ in range(steps):
        dphi, dr, dv = derivatives(r, v)
        r += h*dr
        phi += h*dphi
        v += h*dv
        r_vals.append(r)
        phi_vals.append(phi)     
    return np.array(r_vals), np.array(phi_vals)

def plot(h, tau_end):
    r_vals, phi_vals = forward_euler(h, tau_end)
    fig, ax = plt.subplots(figsize=(7,5))
    ax.plot(r_vals*np.cos(phi_vals), r_vals*np.sin(phi_vals), label='Trajectory',color='blue')
    theta = np.linspace(0,2*np.pi,360)
    ax.plot(2*M*np.cos(theta), 2*M*np.sin(theta), label='Event horizon', color='black')
    ax.legend()
    ax.grid()
    ax.set_aspect('equal')
    ax.set_title('Particle Trajectory in Schwarzchild Spacetime')
    plt.show()
    
# plotting part (d):    
plot(0.01, 200)

# plotting part (e):
plot(0.01, 20000)