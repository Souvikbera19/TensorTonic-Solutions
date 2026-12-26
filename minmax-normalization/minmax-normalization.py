import numpy as np

def minmax_scale(X: list, axis: int = 0, eps: float = 1e-12) -> np.ndarray:
    """
    Returns a floating-point NumPy array matching the shape of X.
    """
    # Write code here
    row = len(X)
    col = len(X[0])
    res= [[0.0]*col for _ in range(row)]
    if axis == 0:
        # col
        for j in range(col):
            mat = [X[i][j] for i in range(row)]
            mn = min(mat)
            mx = max(mat)

            for i in range(row):
                res[i][j]=  (X[i][j]-mn)/(mx-mn) if (mx-mn)!=0 else 0.0
        return np.asarray(res)

    for i in range(row):
        mat = [X[i][j] for j in range(col)]

        mn = min(mat)
        mx = max(mat)

        for j in range(col):
            res[i][j]= (X[i][j]-mn)/(mx-mn) if (mx-mn)!=0 else 0.0

    return np.asarray(res)

    
        