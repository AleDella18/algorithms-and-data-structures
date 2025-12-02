def maxProduct(nums):
    res = float("-inf")
    currMin, currMax = 1,1

    for n in nums:
        tmp = n*currMax
        currMax = max(tmp,currMin*n,n)
        currMin = min(tmp,n,currMin*n)
        res = max(res,currMax)
    
    print(res)
    return


# test 1
maxProduct([1,2,-3,4])

# test 2
maxProduct([-2,-1])
