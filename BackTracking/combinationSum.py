from collections import deque

def computeSum(nums):
    res = 0
    for i in range(len(nums)):
        res+=nums[i]
    return res


def combinationSum(nums,target):
    # initialise result
    res = []
    # initialise a queue
    q = deque()

    # initialise the queue
    for i in range(len(nums)):
        if nums[i] <target:
            q.append([nums[i]])
        elif nums[i]==target:
            res.append([nums[i]])

    while q:
        curr = q.popleft()
        index = nums.index(curr[-1])
        sum = computeSum(curr)
        # try all possibilities
        for i in range(index, len(nums)):
            # checks if not reach the target (retry all possibilities)
            if sum+nums[i]<target:
                add = curr+[nums[i]]
                q.append(add)

            # checks if reached target
            elif sum+nums[i]==target:
                add = curr+[nums[i]]
                res.append(add)

    return


# test 1
combinationSum([2,5,6,9],9)

# test 2
combinationSum([3,4,5],16)

# test 3
combinationSum([3],5)
