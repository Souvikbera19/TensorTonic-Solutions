def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    # Write code here
    ord:dict = {}
    i=0
    for val in ordering:
        if val not in ord:
            ord[val] = len(ord)
    return [ord[v] for v in values]
    pass