def jump(nums):
    i = 0
    res = 0

    while i <len(nums)-1:
        l = min(i+nums[i], len(nums))
        max = 0
        
        if l<len(nums)-1:
            for j in range(i+1, l+1):
                if nums[j]>= max:
                    i = j
                    max = nums[j]
        
            res +=1
        else:
            print(res+1)
            return
    
    print(res)
    return

# test 1
jump([2,4,1,1,1,1])

# test 2
jump([2,1,2,1,0])

# test 3
jump([0])

# test 4
jump([1,2,3])

# test 4
jump([1,2,1,1,1])
        
        

