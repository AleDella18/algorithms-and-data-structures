def unboundedKnapsack(profit,weight,capacity):
    n,m = len(profit), capacity
    dp = [0]*(m+1)

    for item in range(n):
        nextdp = [0]*(m+1)
        for c in range(1,m+1):
            skip = dp[c]
            include = 0

            if c-weight[item]>=0:
                include = profit[item] + nextdp[c-weight[item]]

            nextdp[c] = max(skip,include)

        dp = nextdp

    print(dp[capacity])
    return


# test 1
unboundedKnapsack([4,4,7,1],[5,2,3,1],8)