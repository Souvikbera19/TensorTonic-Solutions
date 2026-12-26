def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    # Write code here
    ord = {}
    i=0
    for val in ordering:
        if val not in ord:
            ord[val] = ord.get(val,0)+i 
            i+=1

    ans = []
    for value in values:
        ans.append(ord[value])
    return ans     
    pass