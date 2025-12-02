def has_duplicate(N):
    l = len(N)
    for i in range(l):
        for j in range(i+1,l):
            if (N[i]==N[j]):
                return True
    return False

