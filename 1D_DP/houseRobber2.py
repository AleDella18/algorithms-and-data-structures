#1D DP with bottom up approach (tabulation)
def rob(nums):
    
    def helper(nums):
        n1,n2 = 0,0
        for n in nums:
            tmp = max(n2,n1+n)
            n1 = n2
            n2 = tmp
        
        return n2
    
    print(max(nums[0],helper(nums[:-1]), helper(nums[1:])))
    return

# test 1
rob([3,4,3])

# test 2
rob([2,9,8,3,6])

# test 3
rob([6])