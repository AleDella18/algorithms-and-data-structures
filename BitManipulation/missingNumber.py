def missingNumber(nums):
    n = 0
    for e in nums:
        n+=2**e

    i = 0
    while n:
        if not (n&1):
            print(i)
            return
        
        i+=1
        n=n>>1
    
    print(i)
    return

# test 1
missingNumber([1,2,3])

# test 2
missingNumber([0,2])

# test 3
missingNumber([3,0,1])


