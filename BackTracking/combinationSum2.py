from collections import deque
from collections import Counter


def computeSum(curr):
    res = 0
    for i in range(len(curr)):
        res+= curr[i]
    return res


def combinationSum(candidates, target):
    # initialise the res
    res = []

    candidates.sort()

    # initialise the queue
    q = deque()

    for i in range(len(candidates)):

        # choose if add the duplicate (this is guarateed by the previous sorting)
        if i>0 and candidates[i]==candidates[i-1]:
            if q:
                sum = computeSum(q[-1])
                if sum+candidates[i]<target:
                    q.append(q[-1]+[candidates[i]])
                elif sum+candidates[i]==target:
                    res.append(q[-1]+[candidates[i]])

        elif candidates[i]< target:
            q.append([candidates[i]])
        elif candidates[i]==target:
            res.append([candidates[i]])
    
    while q:
        curr = q.popleft()
        sum = computeSum(curr)

        for i in range(len(candidates)):
            # checks if match to target
            if sum+candidates[i]==target and candidates[i] not in curr:
                res.append(curr+[candidates[i]])
            
            # checks if add to queue
            elif sum+candidates[i]<target and candidates[i] and candidates[i] not in curr:
                q.append(curr+[candidates[i]])

    res = [list(t) for t in set(tuple(sorted(subset)) for subset in res)]

    print(res)
    return res


# test 1
combinationSum([9,2,2,4,6,1,5], 8)

# test 2
combinationSum([1,2,3,4,5],7)

# test 3
combinationSum([2,5,2,1,2],5)

# test 4
combinationSum([1,1],1)