def kanspasack(profit,weight,capacity):
    n,m = len(profit),capacity
    dp = [[0]*(m+1) for _ in range(n)]

    # fill first row and column to reduce edge cases
    for c in range(m+1):
        if weight[0]<=c:
            dp[0][c]=profit[0]
    
    for item in range(1,len(profit)):
        for c in range(1,m+1):
            skip = dp[item-1][c]
            include = 0

            if weight[item]<=c:
                include = dp[item-1][c-weight[item]] + profit[item]
            
            dp[item][c]= max(skip,include)
    
    print(dp[n-1][m])
    return

# test 1
kanspasack([4,4,7,1],[5,2,3,1],8)


# VERY IMPORTANT REMARK
# the space complexity can be optimized from 0(n*m) to O(m) 
# by simply keeping track of the current row and the prev

