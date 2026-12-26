def frequency_encoding(values: list) -> list:
    """
    Returns the relative frequency of every input value.
    """
    # Write code here
    freq : dict = {}
    for v in values:
        freq[v] = freq.get(v,0) + 1
    return [freq[v]/len(values) for v in values]
    pass