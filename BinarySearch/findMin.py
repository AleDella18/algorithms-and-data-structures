def findMin(nums):
    end = len(nums)-1
    begin = 0
    res = nums[begin]
    while (begin<=end):
        m = (begin+end)//2
        if (nums[m]>= res):
            begin = m+1
        elif (nums[m]<res):
            res = nums[m]
            end = m-1
    print(res)
    return
        

# test1
findMin([3,4,5,6,1,2])

# test2
findMin([4,5,0,1,2,3])

# test3
findMin([4,5,6,7])

# test4
findMin([2,1])