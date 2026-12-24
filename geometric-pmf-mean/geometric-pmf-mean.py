import numpy as np

def geometric_pmf_mean(k: list, p: float) -> dict:
    """
    Returns a dictionary with pmf and mean.
    """
    # Write code here
    k_arr = np.asarray(k,dtype=float)
    pmf = ((1-p)**(k_arr-1))*p

    return {"pmf":pmf,"mean":1/p}
    pass