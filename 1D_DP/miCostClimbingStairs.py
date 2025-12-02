# 1D DP bottom up (tabulation)
def minCostClimbingStairs(cost):
    if len(cost)==1:
        print(cost[0])
        return
    
    n1,n2 = cost[0],cost[1]

    for i in range(2,len(cost)):
        tmp = n2
        n2 = min(n1+cost[i],n2+cost[i])
        n1 = tmp
    
    print(min(n1,n2))
    return


# test 1
minCostClimbingStairs([1,2,3])

# test 2
minCostClimbingStairs([1,2,1,2,1,1,1])
    