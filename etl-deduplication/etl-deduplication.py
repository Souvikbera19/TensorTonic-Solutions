def deduplicate(records: list, key_columns: list, strategy: str) -> list:
    """
    Returns a list of selected records.
    """
    # Write code here
    ans = []
    ord = []
    grp = {}
    for record in records:
        key = tuple(record[column] for column in key_columns)

        if key not in grp:
            grp[key]= []
            ord.append(key)
        grp[key].append(record)

    for key in ord:
        group = grp[key]

        if strategy=="first":
            ans.append(group[0])
        elif strategy=="last":
            ans.append(group[-1])

        else:
            ans.append(min(group,key = lambda record: sum(value is None for value in record.values())))

    return ans
    pass