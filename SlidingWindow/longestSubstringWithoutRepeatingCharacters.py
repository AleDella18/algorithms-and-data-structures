def lengthOfLongestSubstring(s):
    # initialise an hash set (allows search, add and remove in O(1))
    window = set()
    res = 0
    begin = 0

    for end in range(len(s)):
        # checks if inside the window (hence duplicate detected and 
        # reduce the window such that we have no duplicates)
        while s[end] in window:
                window.remove(s[begin])
                begin+=1

        window.add(s[end])
        res = max(res, end-begin+1)
    
    print(res)
    return


# test 1
lengthOfLongestSubstring("zxyzxyz")

# test 2
lengthOfLongestSubstring("xxxx")
