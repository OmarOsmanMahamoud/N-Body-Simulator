import matplotlib.pyplot as plt
import numpy as np
from numpy import pi as π

#consts
G = 4*π**2
ti, tf = 0, 10**3
dt = 0.01
N = 10**3

# pvs : position (x, y) and velocity (x, y) storage
pvs=np.array([np.zeros((4, N)), # Soleil
            np.zeros((4, N)), # Terre
            np.zeros((4, N)) # mars
])

# x0, y0 ,vx0, vy0
corps = [
    [0,      0, 0, 0],                   # Soleil
    [1,      0, 0, 6.281991687112502],    # Terre
    [1.5237, 0, 0, 5.0867271316753815]   # mars
]

# filling the initial conditions
for i in range(len(corps)):
    pvs[i][:,0]=corps[i]

# solar mass
mass = [
    1,                          # Sun
    3.002513826043238e-06,      # Earth
    3.2267471091000503e-07 # mars
]

def g(t,x):
    i, k = t
    x1, y1 = x
    x2, y2 = pvs[k][:2,i]
    m = mass[k]
    return np.array([-G*m*(x1-x2)/(((x1-x2)**2+(y1-y2)**2)**0.5)**3, -G*m*(y1-y2)/(((x1-x2)**2+(y1-y2)**2)**0.5)**3])

def f(t,v):
    vx, vy = v
    return np.array([vx, vy])


def symplectic_euler(N,h):
    for i in range(N-1):

        # updating v_{n+1} with x_n for  all bodies
        for j in range(len(pvs)):
            pvs[j][2:, i+1] = pvs[j][2:, i]
            for k in range(len(pvs)):
                if k != j:
                    pvs[j][2:, i+1] += g((i, k), pvs[j][:2, i])*h
        # print("v_n updating \n")
        # print(pvs[1][:, 0],'\n')
        # print(pvs[1][:, 1], '\n')

        # updating x_{n+1} with v_{n+1}
        for j in range(len(pvs)):
            pvs[j][:2, i+1] = pvs[j][:2, i] + f((i, k), pvs[j][2:, i+1])*h
        # print("x_n updating \n")
        # print(pvs[1][:, 0],'\n')
        # print(pvs[1][:, 1], '\n')


resultat=symplectic_euler(N, dt)

for i in range(len(pvs)):
    plt.plot(pvs[i][0], pvs[i][1], label=f"time step = {dt} years")
plt.show()

# plt.legend()
# # plt.savefig('symlectic_euler.png')