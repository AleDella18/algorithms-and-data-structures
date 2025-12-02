def partitionLabels(s):
    count = {}

    for c in s:
        count[c] = 1+count.get(c,0)
    
    res = []
    l = 0
    letters = set()

    for c in s:
        l+=1
        count[c]-=1
        if c not in letters:
            letters.add(c)

        if not count[c]:
            letters.remove(c)

            if not len(letters):
                res.append(l)
                l = 0
                letters = set()
    
    if l:
        res.append(l)
    
    print(res)
    return


# test 1
partitionLabels("xyxxyzbzbbisl")

# test 2
partitionLabels("abcabc")
