import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    pmf = [(p**X)*((1-p)**(1-X)) for X in x]
    return {"pmf":pmf,"mean":p,"variance":p*(1-p)}
    pass