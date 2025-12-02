def top_K_Frequent(nums,k):
    D = [0]*2001
    l = len(nums)
    norm = 1000
    for i in range(l):
        D[nums[i]+norm] += 1
    res = []
    while (k>0):
        max = 0
        for i in range(2001):
            if (D[i] > max):
                max = D[i]
                posmax = i
        res.append(posmax-norm)
        D[posmax] = 0
        k-=1
    return res





    
# test 1
top_K_Frequent([1,2,2,3,3,3], k = 2)

# test 2
top_K_Frequent([7,7], k = 1)
