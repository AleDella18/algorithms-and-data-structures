def coinChange(coins,amount):
    dp = [amount+1]*(amount+1)
    dp[0] = 0

    for a in range(1,amount+1):

        for coin in coins:
            if coin<=a:
                dp[a] = min(dp[a],1+dp[a-coin])
    
    if dp[amount]!= amount+1:
        print(dp[amount])
    else:
        print(-1)
    
    return


# test 1
coinChange([1,5,10],12)

# test 2
coinChange([2],3)

# test 3
coinChange([1],0)