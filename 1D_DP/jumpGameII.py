def jump(nums):
    dp = [float("inf")]*len(nums)
    dp[len(nums)-1] = 0

    for i in range(len(nums)-2,-1,-1):
        
        l = min(i+nums[i]+1, len(nums))
        for j in range(i,l):
            dp[i] = min(dp[i], dp[j]+1)
    
    print(dp[0])
    return


# test 1
jump([2,4,1,1,1,1])

# test 2
jump([2,1,2,1,0])
