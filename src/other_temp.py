####Vasicek Rates Simulator Model####


## We will simulate a discrete version of Vasickeck model drt = k(theta-rt)*dt + sigma*dBt

# Euler discretization allows us to use the following rt+delta  t = rt + k(theta - rt)*deltat + sigma*sqrt(deltat*e)
import numpy as np
from math import sqrt
import matplotlib.pyplot as plt

kappa = 0.3
theta = 0.1
sigma = 0.02
r0 = 0.25
T= 1
N= 100

dt = T/N

def vasicek_path(r0, kappa, theta, sigma, dt, N):
    rt = [r0] 
    for t in range(1,N):
        e = np.random.standard_normal()
        vas = rt[t-1] + kappa*(theta - rt[t-1])*dt + sigma*sqrt(dt)*e
        rt.append(vas)
    return rt

#Montecarlo Simulation
def mc_vas(n_paths,r0, kappa, theta, sigma, dt, N):
    traj_matr = []
    for i in range(n_paths):
        traj_matr.append(vasicek_path(r0, kappa, theta, sigma, dt, N))
    return traj_matr

# Ahora tengo n_paths trayectorias de tasas. Puedo utliziar la ultima de cada trayectoria para tener una muestra del horizonte de tasas!
# Con eso luego puedo calcular media, std deviation, VaR, etc

def get_rt(paths):
    #Takes last column of Path matrix
    rti = []
    for path in paths:
        rti.append(path[-1])
    return rti

def rt_descriptive(rates):
    # Takes a path of returns and returns (pun intended) a small set of descriptive statisics
    mean_rt = np.mean(rates)
    std_rt = np.std(rates)
    p_95 = np.percentile(rates, 95)
    return mean_rt, std_rt, p_95

def rt_to_prices(rates,T):
    #For a given vector of rate retuns it transforms those rates to prices
    price_dist = []
    for i in rates:
        pt = 1/(1+i)**T
        price_dist.append(pt)
    return price_dist

def pnl(price_dist,r0,T):
    #takes a distribution of prices and calculates PnL
    pnl=[]
    p0 = 1/(1+r0)**T
    for price in price_dist:
        pnl_i = price - p0
        pnl.append(pnl_i)
    return pnl


def historical_var(returns, alpha):
    #Sorting returns
    sorted_rets = sorted(returns)
    #tail
    tail_prob = 1-alpha
    idx = int(tail_prob*len(sorted_rets))

    q= sorted_rets[idx]
    var = -q
    return var


def historical_es(returns,alpha):
    """Historical Expected Shortfall (ES) at confidence level alpha.
Computes the average loss among the worst (1 - alpha) fraction of returns."""

    returns_sorted = sorted(returns)
    tails = 1-alpha
    indice = int(tails*len(returns_sorted))
    avg_return = sum(returns_sorted[:indice+1])/len(returns_sorted[:indice+1])
    return avg_return*-1


def plot_traj(traj, theta, n_traj = 50):
    for i in traj[:n_traj]:
        plt.plot(i)
    plt.axhline(y = theta, linestyle = "--", color ="red")
    plt.show()

vas_simple = vasicek_path(r0, kappa, theta, sigma, dt, N)
monte_vas = mc_vas(1000)
last_rate_path = get_rt(monte_vas)
prices = rt_to_prices(last_rate_path,T)
p_n_l = pnl(prices, r0, T)


plot_traj(monte_vas,theta,n_traj =50)

          
def hist(rt):
    avg = np.mean(rt)
    plt.hist(rt, bins=30)
    plt.axvline(x= avg, color = "red")
    plt.show()

hist(p_n_l)

