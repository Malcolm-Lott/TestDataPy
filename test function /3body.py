import numpy as np
import matplotlib.pyplot as plt

# Physical constants and parameters
G = 1.0        # gravitational constant (set to 1 for simplicity)
m1 = 1.0       # mass of first body
m2 = 1.0       # mass of second body
M = m1 + m2    # total mass

# Initial conditions (in the center-of-mass frame)
r1 = np.array([-0.5, 0.0])     # initial position of m1
r2 = np.array([0.5, 0.0])      # initial position of m2
v1 = np.array([0.0, 0.8])      # initial velocity of m1
v2 = np.array([0.0, -0.8])     # initial velocity of m2

# Time parameters
dt = 0.001
t_end = 20
steps = int(t_end / dt)

# Arrays to store positions
r1s, r2s = [], []

def acceleration(r1, r2):
    """Compute gravitational acceleration on each body."""
    r = r2 - r1
    dist3 = np.linalg.norm(r)**3
    a1 =  G * m2 * r / dist3
    a2 = -G * m1 * r / dist3
    return a1, a2

def rk4_step(r1, v1, r2, v2, dt):
    """Perform one RK4 integration step."""
    a1, a2 = acceleration(r1, r2)

    # k1
    k1v1, k1v2 = a1, a2
    k1r1, k1r2 = v1, v2

    # k2
    a1, a2 = acceleration(r1 + 0.5*dt*k1r1, r2 + 0.5*dt*k1r2)
    k2v1, k2v2 = a1, a2
    k2r1, k2r2 = v1 + 0.5*dt*k1v1, v2 + 0.5*dt*k1v2

    # k3
    a1, a2 = acceleration(r1 + 0.5*dt*k2r1, r2 + 0.5*dt*k2r2)
    k3v1, k3v2 = a1, a2
    k3r1, k3r2 = v1 + 0.5*dt*k2v1, v2 + 0.5*dt*k2v2

    # k4
    a1, a2 = acceleration(r1 + dt*k3r1, r2 + dt*k3r2)
    k4v1, k4v2 = a1, a2
    k4r1, k4r2 = v1 + dt*k3v1, v2 + dt*k3v2

    # Combine
    r1_new = r1 + (dt/6)*(k1r1 + 2*k2r1 + 2*k3r1 + k4r1)
    r2_new = r2 + (dt/6)*(k1r2 + 2*k2r2 + 2*k3r2 + k4r2)
    v1_new = v1 + (dt/6)*(k1v1 + 2*k2v1 + 2*k3v1 + k4v1)
    v2_new = v2 + (dt/6)*(k1v2 + 2*k2v2 + 2*k3v2 + k4v2)

    return r1_new, v1_new, r2_new, v2_new

# Integration loop
for _ in range(steps):
    r1s.append(r1.copy())
    r2s.append(r2.copy())
    r1, v1, r2, v2 = rk4_step(r1, v1, r2, v2, dt)

r1s, r2s = np.array(r1s), np.array(r2s)

# Plot the results
plt.figure(figsize=(6,6))
plt.plot(r1s[:,0], r1s[:,1], label='Body 1')
plt.plot(r2s[:,0], r2s[:,1], label='Body 2')
plt.scatter(0,0,color='k',marker='+',label='Center of Mass')
plt.xlabel('x')
plt.ylabel('y')
plt.title('Two-body Gravitational Orbit')
plt.axis('equal')
plt.legend()
plt.show()