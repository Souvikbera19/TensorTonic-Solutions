import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    # return np.array(A).T
    dim = (np.array(A)).shape
    # return dim
    trans = np.empty((dim[1],dim[0]))

    n = dim[0]
    m = dim[1]

    for i in range(n):
        for j in range(m):
            trans[j][i]=A[i][j]

    return trans

    pass
