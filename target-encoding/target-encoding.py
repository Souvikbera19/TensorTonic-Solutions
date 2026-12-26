def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    # Write code here
    mpp = {}
    cnt= {}
    for i in range(len(categories)):
        mpp[categories[i]]=mpp.get(categories[i],0.0)+targets[i]
        cnt[categories[i]] = cnt.get(categories[i],0)+1
    ans = []
    for x in categories:
        ans.append(mpp[x]/cnt[x])

    return ans
    pass