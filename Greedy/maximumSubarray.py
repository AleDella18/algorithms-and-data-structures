def maxSubArray(nums):
    res = float("-inf")
    curr = 0

    for n in nums:
        curr+= n
        res = max(res,curr)

        if curr<0:
            curr = 0
        
    
    print(res)
    return



# test 1
maxSubArray([2,-3,4,-2,2,1,-1,4])

# test 2
maxSubArray([-1])
