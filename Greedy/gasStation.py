def canCompleteCircuit(gas,cost):
    # lets guarantee is possible to do travers all gas stations
    # this will allaw to apply the greedy strategy
    if sum(gas) < sum(cost):
        print(-1)
        return
    
    tcost = 0
    start = 0

    for i in range(len(gas)):
        tcost += gas[i]-cost[i]
        
        # if the cost is negative, this means that this is not a valid start
        # we need to try the next one
        if tcost<0:
            tcost = 0
            start = i+1
    
    print(start)
    return



# test 1  
canCompleteCircuit([1,2,3,4],[2,2,4,1])

# test 2
canCompleteCircuit([1,2,3],[2,3,2])

# test 3
canCompleteCircuit([1,2,3,4,5],[3,4,5,1,2])
