import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

#Parameters
N = 100
rho = 0.8
L = (N / rho)**(1/3)
dt = 0.009
steps = 500

sigma = 1.0
epsilon = 1.0
mass = 1.0

#Initialization
def init_positions(N, L):
    n = int(np.ceil(N**(1/3)))
    coords = np.linspace(0, L, n, endpoint=False)
    pos = np.array(np.meshgrid(coords, coords, coords)).T.reshape(-1,3)
    return pos[:N]

def init_velocities(N, T=1.0):
    v = np.random.normal(0, np.sqrt(T/mass), (N,3))
    v -= np.mean(v, axis=0)
    return v

#Force Calculation
def lj_force(pos, L):
    N = len(pos)
    forces = np.zeros_like(pos)
    U = 0.0
    for i in range(N):
        for j in range(i+1, N):
            rij = pos[i] - pos[j]
            rij -= L * np.round(rij/L)  # minimal image
            r2 = np.dot(rij, rij)
            if r2 < (3*sigma)**2:
                inv_r2 = 1.0 / r2
                inv_r6 = inv_r2**3
                inv_r12 = inv_r6**2
                f = 24*epsilon*inv_r2*(2*inv_r12 - inv_r6) * rij
                forces[i] += f
                forces[j] -= f
                U += 4*epsilon*(inv_r12 - inv_r6)
    return forces, U

#Velocity-Verlet
def velocity_verlet(pos, vel, L, dt):
    forces, U = lj_force(pos, L)
    pos += vel*dt + 0.5*forces/mass*dt**2
    pos %= L
    new_forces, U_new = lj_force(pos, L)
    vel += 0.5*(forces + new_forces)/mass*dt
    return pos, vel

#Simulation Setup
pos = init_positions(N, L)
vel = init_velocities(N, T=1.0)

#Animation Loop
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
scat = ax.scatter(pos[:,0], pos[:,1], pos[:,2], s=30, c='blue')

ax.set_xlim([0, L])
ax.set_ylim([0, L])
ax.set_zlim([0, L])
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_zlabel("z")

def update(frame):
    global pos, vel
    pos, vel = velocity_verlet(pos, vel, L, dt)
    scat._offsets3d = (pos[:,0], pos[:,1], pos[:,2])
    return scat,

ani = FuncAnimation(fig, update, frames=steps, interval=50, blit=False)
plt.show()
