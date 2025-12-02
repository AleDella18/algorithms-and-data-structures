def subsetsWithDup(nums):
    # initialise the res
    res = [[]]

    for i in range(len(nums)):

        for j in range(len(res)):

            # first choice add the given num
            res.append(res[j]+[nums[i]])

            # second choice: don't add nothing

    res = [list(t) for t in set(tuple(sorted(subset)) for subset in res)]
    print(res)
    return


# test 1
subsetsWithDup([1,2,1])

# test 2
subsetsWithDup([7,7])