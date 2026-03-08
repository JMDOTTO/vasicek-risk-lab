import numpy as np
from math import sqrt

def vasicek_path(r0, kappa, theta, sigma, dt, N):
    rt = [r0] 
    for t in range(1,N):
        e = np.random.standard_normal()
        vas = rt[t-1] + kappa*(theta - rt[t-1])*dt + sigma*sqrt(dt)*e
        rt.append(vas)
    return rt

def simulate_vasicek_paths(n_paths,r0, kappa, theta, sigma, dt, N):
    #Montecarlo Simulation
    traj_matr = []
    for i in range(n_paths):
        traj_matr.append(vasicek_path(r0, kappa, theta, sigma, dt, N))
    return traj_matr

# Ahora tengo n_paths trayectorias de tasas. Puedo utliziar la ultima de cada trayectoria para tener una muestra del horizonte de tasas!
# Con eso luego puedo calcular media, std deviation, VaR, etc

def get_terminal_rate(paths):
    #Takes last value of each trajectory
    rti = []
    for path in paths:
        rti.append(path[-1])
    return rti