def maxProfit(prices):
    dp = [0]*(len(prices)+2)
    currMax = [prices[len(prices)-1],len(prices)-1]

    for i in range(len(prices)-2,-1,-1):
        
        if prices[i]<currMax[0]:
            dp[i]=max(dp[i+1],currMax[0]-prices[i]+dp[currMax[1]+2])

        if prices[i]<prices[i+1]:
            dp[i]=max(dp[i],prices[i+1]-prices[i]+dp[i+3])
        
        elif prices[i]>=currMax[0]:
            currMax=[prices[i],i]
            dp[i]=dp[i+1]
    
    print(dp[0])
    return


#test 1
maxProfit([1,3,4,0,4])

# test 2
maxProfit([1,3,4,2,0,4])

# test 3
maxProfit([2,1,4])



