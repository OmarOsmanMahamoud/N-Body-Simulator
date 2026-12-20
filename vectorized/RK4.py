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

def y(t,rj):
    i, k = t
    x1, y1, vx, vy = rj
    x2, y2, vx1, vx2 = pvs[k][:,i]  # noqa: RUF059
    m = mass[k]
    return np.array([vx, vy, -G*m*(x1-x2)/(((x1-x2)**2+(y1-y2)**2)**0.5)**3, -G*m*(y1-y2)/(((x1-x2)**2+(y1-y2)**2)**0.5)**3])


def RK_4(f, N, h): #faut peut-etre inverser le sens du tableau que retourne  y

    for i in range(N-1): # iteration sur les N colonnes
    
        for j in range(len(pvs)): # iteration sur un corps j
    
            pvs[j][:,i+1]=pvs[j][:,i]
    
            for k in range(len(pvs)): # iteration sur les interaction avec les N-1 corps au alentours
    
                if k != j: # le corps n'interagit pas avec lui même

                    k1= f((i,k), pvs[j][:,i])
                    k2= f((i,k), pvs[j][:,i]+k1*h/2)
                    k3= f((i,k), pvs[j][:,i]+k2*h/2)
                    k4= f((i,k), pvs[j][:,i]+k3*h)
    
                    pvs[j][:,i+1]+=h*(k1+2*k2+2*k3+k4)/6

resultat=RK_4(y, N, dt)


print(pvs.shape)
for i in range(len(pvs)):
    plt.plot(pvs[i][0], pvs[i][1])
plt.show()