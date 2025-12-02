from collections import deque

def permute(nums):
    # initialise the queue
    q = deque()
    # add the single elements
    for i in range(len(nums)):
        q.append([nums[i]])
    
    # intialise the res
    res = []
    
    while q:
        curr = q.popleft()

        # checks if it is a valid permutation
        if len(curr)==len(nums):
            res.append(curr)
        
        for num in nums:
            if num not in curr:
                q.append(curr+[num])
    print(res)
    return




# test 1
permute([1,2,3])

# test 2
permute([7])

# test 2
permute([1,2])