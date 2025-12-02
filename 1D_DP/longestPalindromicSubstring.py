def longestPalindrom(s):
    longest = [0,0,0]

    for i in range(len(s)):

        # odd lenght
        l,r = i,i
        while l>=0 and r<len(s) and s[l]==s[r]:
            if r-l+1>longest[0]:
                longest[0]= r-l+1
                longest[1]=l
                longest[2]=r
            l-=1
            r+=1
        
        # even lenght
        l,r = i, i+1
        while l>=0 and r<len(s) and s[l]==s[r]:
            if r-l+1>longest[0]:
                longest[0] = r-l+1
                longest[1]= l
                longest[2]= r
            
            l-=1
            r+=1
    
    print(s[longest[1]:longest[2]+1])
    return


# test 1
longestPalindrom("ababd")

# test 2
longestPalindrom("abbc")
