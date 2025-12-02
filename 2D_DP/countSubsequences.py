def numDistinct(s,t):
    dp = [[0]*(len(t)+1) for _ in range(len(s)+1)]
    
    for r in range(len(s),-1,-1):
        dp[r][len(t)]=1

    for r in range(len(s)-1,-1,-1):
        for c in range(len(t)-1,-1,-1):

            # checks if equal
            if (t[c]==s[r] and len(t)-c<=len(s)-r):
                dp[r][c]=dp[r+1][c+1]+dp[r+1][c]
            
            else:
                dp[r][c]=dp[r+1][c]
        
    print(dp[0][0])
    return


# test 1
numDistinct("caaat","cat")

# test 2
numDistinct("xxyxy","xy")

# test 3
numDistinct("rabbbit","rabbit")