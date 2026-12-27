import numpy as np
import math
def impute_missing(X: list, strategy: str = "mean") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as X.
    """
    # Write code here
    def fill_val(arr):
        if(len(arr)) == 0:
            return 0.0
        if strategy == "mean":
            return sum(arr)/len(arr)

        ordered = sorted(arr)
        mid = len(ordered)//2

        if len(ordered)%2==1:
            return ordered[mid]

        return (ordered[mid-1]+ ordered[mid])/2

    


            
    if np.ndim(X[0])==0:
        # 1 dimensional
        values = [float(value) for value in X]
        fill = fill_val([value for value in values if not math.isnan(value)])
        return np.array([fill if math.isnan(value) else value for value in values])

    res= [[float(value) for value in row]for row in X]

    for col in range(len(res[0])):
        fill = fill_val([row[col] for row in res if not math.isnan(row[col])])
        for row in res:
            if math.isnan(row[col]):
                row[col]=fill
    return np.array(res)
    pass