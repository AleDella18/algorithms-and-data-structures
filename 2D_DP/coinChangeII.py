def change(amount,coins):
    dp = [0]*(amount+1)
    dp[0]=1

    for i in range(len(coins)):
        curr = [0]*(amount+1)

        for a in range((amount+1)):
            curr[a] = dp[a]
            if coins[i]<=a:
                curr[a]+=curr[a-coins[i]]
        
        dp = curr
    
    print(dp[amount])
    return


# test 1
change(4,[1,2,3])

# test 2
change(7,[2,4])