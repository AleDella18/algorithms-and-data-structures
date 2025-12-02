def findDuplicate(nums):
    # to solve this problem we can apply Floyd's algorithm
    # (it returns the beginning of a cycle in a linked list)
    
    # first step: find the intersection between slow and fast pointer
    slow,fast=nums[0],nums[nums[0]]
    while slow!=fast:
        slow=nums[slow]
        fast=nums[nums[fast]]
    
    # second step: find the meeting node between the beginnig of the linked list
    #              and the intersection (this is the beginnig of the cycle)
    slow2=0
    while slow2!=slow:
        slow2=nums[slow2]
        slow=nums[slow]
    return slow


# test1
findDuplicate([1,2,3,2,2])

# test2
findDuplicate([1,2,3,4,4])


