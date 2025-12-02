def minDistance(word1,word2):
    dp = [[0]*(len(word1)+1) for _ in range(len(word2)+1)]

    for c in range(len(word1)+1):
        dp[len(word2)][c]= len(word1)-c
    
    for r in range(len(word2)+1):
        dp[r][len(word1)]= len(word2)-r

    for r in range(len(word2)-1,-1,-1):
        for c in range(len(word1)-1,-1,-1):

            # checks if equal
            if word1[c]==word2[r]:
                dp[r][c]= dp[r+1][c+1]
            
            # check if diff
            else:
                dp[r][c] = 1+min(dp[r][c+1], dp[r+1][c+1],dp[r+1][c])

    print(dp[0][0])
    return


# test 1
minDistance("monkeys","money")

# test 2
minDistance("neatcdee","neetcode")
