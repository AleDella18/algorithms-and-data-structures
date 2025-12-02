def countSubstrings(s):
    count = 0

    for i in range(len(s)):
        
        # count odd
        l,r = i,i
        while l>=0 and r<len(s) and s[l]==s[r]:
            count+=1
            l-=1
            r+=1
        
        # count even
        l,r = i,i+1
        while l>=0 and r<len(s) and s[l]==s[r]:
            count+=1
            l-=1
            r+=1
    
    print(count)
    return


# test 1
countSubstrings("abc")

# test 2
countSubstrings("aaa")