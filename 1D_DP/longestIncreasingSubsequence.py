def lenghtOfLIS(nums):
    dp = [1]*len(nums)

    for i in range(len(nums)-1,-1,-1):
        for j in range(i+1,len(nums)):
            if nums[i]<nums[j]:
                dp[i]= max(dp[i],dp[j]+1)
    
    print(max(dp))
    return


# test 1
lenghtOfLIS([9,1,4,2,3,3,7])

# test 2
lenghtOfLIS([0,3,1,3,2,3])
