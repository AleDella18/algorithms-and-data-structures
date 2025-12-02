def canPartition(nums):
    if sum(nums)%2:
        print("false")
        return
    
    dp = set()
    dp.add(0)
    target = sum(nums)//2

    for i in range(len(nums)-1,-1,-1):
        nextdp = set()
        for n in dp:
            nextdp.add(n)
            if nums[i]+n==target or nums[i]==target:
                print("true")
                return
            
            if nums[i]+n<=target:
                nextdp.add(nums[i]+n)
        
        dp = nextdp
    
    print("false")
    return

# test 1
canPartition([1,2,3,4])

# test 2
canPartition([1,2,3,4,5])