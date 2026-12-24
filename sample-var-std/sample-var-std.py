import numpy as np
import math
def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    k_arr = np.asarray(x,dtype=float)
    mean_val = np.mean(x,dtype=float)
    sum = 0.0
    for x_i in x:
        sum += (x_i-mean_val)**2
    sum /= (len(x)-1)

    return {"variance":sum,"standard_deviation":math.sqrt(sum)}
    pass