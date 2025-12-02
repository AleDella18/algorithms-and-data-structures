def two_sum(nums,target):
    l = len(nums)
    for i in range(l):
        for j in range(i+1,l):
            if (nums[i]+nums[j]==target):
                return [i,j]
    return

# test 1
two_sum([3,4,5,6],7)

# test 2
two_sum([4,5,6],10)

# test 3
two_sum([5,5],10)

# test 4
two_sum([3,2,3],6)