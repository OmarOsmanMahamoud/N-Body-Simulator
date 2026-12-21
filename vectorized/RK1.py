import matplotlib.pyplot as plt
import numpy as np
from numpy import pi as π

#consts
G = 4*π**2
ti, tf = 0, 10**3
dt = 0.01
N = 10**3

# pvs : position (x, y) and velocity (vx, vy) storage
pvs=np.array([np.zeros((4, N)), # sun
            np.zeros((4, N)), # earth
            np.zeros((4, N)) # mars
])

# x0, y0 ,vx0, vy0
bodies = [
    [0,      0, 0, 0],                   # sun
    [1,      0, 0, 6.281991687112502],    # earth
    [1.5237, 0, 0, 5.0867271316753815]   # mars
]

# filling the initial conditions
for i in range(len(bodies)):

    pvs[i][:,0]=bodies[i]

# solar mass
mass = [
    1,                          # Sun
    3.002513826043238e-06,      # Earth
    3.2267471091000503e-07      # mars
]

accel=[[0,0,0,0], [0,0,0,0], [0,0,0,0]]

def y(t,rj):

    i, k = t

    x1, y1, vx, vy = rj

    x2, y2, vx1, vx2 = pvs[k][:,i]  # noqa: RUF059

    m = mass[k]

    return np.array([vx, vy, -G*m*(x1-x2)/(((x1-x2)**2+(y1-y2)**2)**0.5)**3, -G*m*(y1-y2)/(((x1-x2)**2+(y1-y2)**2)**0.5)**3])


def RK_1(f, N, h):

    for i in range(N-1): # iteration over the N columns
        # print(f"i = {i}, \n")
        for j in range(len(pvs)): # iteration over a body j
            # print(f"j = {j}, \n")
            for k in range(len(pvs)): # iteration over the interaction with the other N-1 bodies
                
                if k != j: # a body j doesn't interact with itself
                    # print(f"k = {k}, \n")
                    # print(f"pvs[j][:,i] = ", pvs[j][:,i], "\n")
                    accel[j][:2]=f((i,k), pvs[j][:,i])[:2] # the bug was present here
                    accel[j][2:]+=f((i,k), pvs[j][:,i])[2:] # storing the acceleration of the bodies before updating their next step
                    # print("accel[j]",accel[j],'\n')

        
        # once all accelerations stored, updating the next step and resetting the accelerations to zero so it doesn't add up
        for l in range(len(pvs)):
            # print("l = ", l, '\n')
            pvs[l][:,i+1]=pvs[l][:,i] + np.array(accel[l])*h
            # print(pvs[l][:,i+1], ' = ', pvs[l][:,i], ' + ', accel[l], ' * ', h)

            accel[l]=[0, 0, 0, 0]

resultat=RK_1(y, N, dt)

# n=1
# print(f" i=0 : {pvs[n][:,0]},'\n'")
# print(accel[n],'\n')
# print(pvs[n][:,1],'\n')
for i in range(len(pvs)):
    plt.plot(pvs[i][0], pvs[i][1], label=f"dt={dt}")
plt.show()

# plt.xlabel('distance in AU')
# plt.ylabel('distance in AU')
# plt.legend()
# plt.savefig("Sun-Earth-Mars.png")
