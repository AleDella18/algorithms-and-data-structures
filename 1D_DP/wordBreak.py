def wordBreak(s,wordDict):
    dp = [False]*(len(s)+1)
    dp[len(s)] = True

    for i in range(len(s)-1,-1,-1):
        
        for w in wordDict:
            if i+len(w)<=len(s) and s[i:i+len(w)]==w:
                dp[i]=dp[i+len(w)]
            
            if dp[i]:
                break
    
    print(dp[0])
    return


# test 1
wordBreak("neetcode",["neet","code"])

# test 2
wordBreak("applepenapple",["apple","pen","ape"])

# test 3
wordBreak("catsincars",["cats","cat","sin","in","car"])