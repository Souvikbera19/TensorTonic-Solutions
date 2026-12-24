import numpy as np

def geometric_pmf_mean(k: list, p: float) -> dict:
    """
    Returns a dictionary with pmf and mean.
    """
    # Write code here
    pmf = []
    for i in range(len(k)):
        pmf.append(((1-p)**(k[i]-1))*p)


    return {"pmf":np.asarray(pmf,dtype=float),"mean":1/p}
    pass