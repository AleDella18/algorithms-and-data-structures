import string

def characterReplacement(s,k):
    # initialise a counter
    count = {letter:0 for letter in string.ascii_uppercase}

    # set the beginnig of the current wind
    begin = 0
    
    # initialise the result
    res = 0
    for end in range(len(s)):
        # increment the count of the current letter, for the current window
        count[s[end]]+=1

        # checks if the window is not valid
        while (end-begin+1)-max(count.values())>k:
            count[s[begin]]-=1
            begin+=1
        
        res = max(res, end-begin+1)
    
    print(res)
    return



# test 1
characterReplacement("XYYX",2)

# test 2
characterReplacement("AAABABB",1)