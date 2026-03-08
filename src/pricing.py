def rt_to_prices(rates,T):
    #For a given vector of rate retuns it transforms those rates to prices.
    #For simplicity we approximate zero-coupon bond prices using 
    #basic discounting rather than the Vasicek closed-form bond pricing formula.
    price_dist = []
    for i in rates:
        pt = 1/(1+i)**T
        price_dist.append(pt)
    return price_dist

def compute_pnl(price_dist,r0,T):
    #takes a distribution of prices and calculates PnL
    pnl=[]
    p0 = 1/(1+r0)**T
    for price in price_dist:
        pnl_i = price - p0
        pnl.append(pnl_i)
    return pnl