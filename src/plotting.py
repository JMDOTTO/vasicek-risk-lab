import matplotlib.pyplot as plt, numpy as np


def plot_traj(traj, theta, n_traj = 50):
    for i in traj[:n_traj]:
        plt.plot(i)
    plt.axhline(y = theta, linestyle = "--", color ="red")
    plt.show()


def plot_hist(rt):
    #Plots an histogram of a distribution and marks its mean
    avg = np.mean(rt)
    plt.hist(rt, bins=30, density = True)
    plt.axvline(x= avg, linestyle = "--",color = "red", label = "Mean PnL")
    plt.xlabel("PnL")
    plt.ylabel("Density")
    plt.legend()
    plt.show()