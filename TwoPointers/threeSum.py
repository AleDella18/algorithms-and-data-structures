def threeSum(nums):
    res = []
    l = len(nums)
    for i in range(l):
        for j in range(i+1,l):
            for k in range(j+1,l):
                if (nums[i]+nums[j]+nums[k]==0):
                    triple = [nums[i],nums[j],nums[k]]
                    triple.sort()
                    if (len(res)==0):
                        res.append(triple)
                    else:
                        Find = False
                        for z in range(len(res)):
                            if (triple==res[z]):
                                Find = True
                        if (not(Find)):
                            res.append(triple)
    return res


# test 1
threeSum([-1,0,1,2,-1,-4])

# test 2
threeSum([0,1,1])