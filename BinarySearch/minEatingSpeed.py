import math

def minEatingSpeed(piles,h):
    k = 1
    l = len(piles)
    while (True):
        # current time to ate each pile
        time = 0
        for i in range(l):
            time += math.ceil(piles[i]/k)
            if (time>h):
                k+=1
                break
        if (time<=h):
            return k
    


# test1
minEatingSpeed([1,4,3,2],9)

# test2
minEatingSpeed([25,10,23,4],4)


# OBSERVATION
# To solve this problem in O(log(n)) we can performe a binary search between 1 (min eating rate)
# and max(piles) (maximum eating rate, evry bigger eating rate will lead to the same total eating time, due
# to the problem constraints)