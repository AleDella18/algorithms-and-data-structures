def interleavingString(s1,s2,s3):
    if len(s1)+len(s2)!=len(s3):
        print(False)
        return
    
    # initialise the dp
    dp = [[False]*(len(s2)+1) for _ in range(len(s1)+1)]

    # set the base case, out of bound s3
    dp[len(s1)][len(s2)]=True

    for r in range(len(s1),-1,-1):
        for c in range(len(s2),-1,-1):
            # checks if: 
            # c in bound 
            # char in s1 at position c match curr char in s3 and
            # it was possible to interleav for the prev char
            if c<len(s2) and s2[c]==s3[r+c] and dp[r][c+1]:
                dp[r][c]=True
            
            if r<len(s1) and s1[r]==s3[r+c] and dp[r+1][c]:
                dp[r][c]=True
    
    print(dp[0][0])
    return


# test 1
interleavingString("aaaa","bbbb","aabbbbaa")

# test 2
interleavingString("","","")

# test 3
interleavingString("abc","xyz","abxzcy")
