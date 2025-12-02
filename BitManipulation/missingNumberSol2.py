def missingNumber(nums):
    res = len(nums)
    for i in range(len(nums)):
        res += i-nums[i]
    print(res)
    return

# test 1
missingNumber([1,2,3])

# test 2
missingNumber([0,2])

# test 3
missingNumber([3,0,1])
