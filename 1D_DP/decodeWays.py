def numDecodings(s):
    dp = {len(s):1}

    for i in range(len(s)-1,-1,-1):

        if s[i]=="0":
            dp[i]=0
        
        else:
            dp[i]=dp[i+1]
        
        if i+1<len(s) and (s[i]=="1" or s[i]=="2" and s[i+1] in "0123456"):
            dp[i]+=dp[i+2]
    
    print(dp[0])
    return

    
    


# test 1
numDecodings("12")

# test 2
numDecodings("01")

# test 3
numDecodings("1201234")

# test 4
numDecodings("10011")
    
