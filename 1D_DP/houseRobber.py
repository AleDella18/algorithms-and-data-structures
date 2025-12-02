def rob(nums):
    n1,n2 = 0,0

    for i in range(len(nums)):
        tmp = max(n2,n1+nums[i])
        n1=n2
        n2=tmp
    
    print(n2)
    return


# test 1
rob([1,1,3,3])

# test 2
rob([2,9,8,3,6])