import numpy as np

def rt_descriptive(rates):
    # Takes a path of rates and returns a small set of descriptive statisics
    mean_rt = np.mean(rates)
    std_rt = np.std(rates)
    p_95 = np.percentile(rates, 95)
    return mean_rt, std_rt, p_95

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