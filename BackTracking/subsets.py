def subsets(nums):
    # initialise the lists of subsets
    res = [[]]
    # iterate inside the distinct numbers
    for i in range(len(nums)):
        # iterate inside the current subsests
        l = len(res)
        for j in range(l):
            # for each subests we have two possible decisions:
            #     1. add to the current subsets
            #     2. not add it

            # add to the current subest
            curr = res[j]+[nums[i]]
            res.append(curr)
    return res


# test 1
subsets([1,2,3])