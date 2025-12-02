def longestCommonSubsequence(text1,text2):
    N,M = len(text1),len(text2)

    dp = [0]*(M+1)
    
    for i in range(len(text1)):
        currRow = [0]*(M+1)

        for j in range(len(text2)):

            # checks if equal
            if text1[i]==text2[j]:
                currRow[j+1]= 1+ dp[j]
            
            # checks if different
            else:
                currRow[j+1]= max(currRow[j],dp[j+1])
        
        dp = currRow
    
    print(dp[M])
    return


# test 1
longestCommonSubsequence("crabt","cat")

# test 2
longestCommonSubsequence("abcd","abcd")

# test 3
longestCommonSubsequence("abcd","efgh")