def canJump(nums):
    goal = len(nums)-1

    for i in range(len(nums)-2,-1,-1):
        if i + nums[i] >= goal:
            goal = i
    
    return not goal
    


# test 1
canJump([1,2,0,1,0])

# test 2
canJump([1,2,1,0,1])

# test 3
canJump([2,5,0,0])

# test 4
canJump([2,1,0,0])