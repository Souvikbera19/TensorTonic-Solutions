def min_max_scaling(data: list) -> list:
    """
    Returns each data column scaled to the range from 0 through 1.
    """
    # Write code here
    row = len(data)
    cols = len(data[0])

    res = [[0.0] * cols for _ in range(row)]

    for j in range(cols):
        col = [data[i][j] for  i in range(row)]
        mn = min(col)
        mx = max(col)

        for i in range(row):
            res[i][j] = (data[i][j] - mn)/(mx-mn) if (mx-mn)!=0 else 0.0

    return res
    pass