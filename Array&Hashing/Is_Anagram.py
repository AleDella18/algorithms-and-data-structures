def is_anagram(s,t):
    # retrive the length
    l1 = len(s)
    l2 = len(t)
    if (l1 != l2):
        return False
    # initialize two counters
    count1 = [0]*26
    count2 = [0]*26
    # count letters in both
    for i in range(l1):
        count1[ord(s[i])-ord('a')] += 1
        count2[ord(t[i])-ord('a')] += 1
    # checks if they have the same letters
    for i in range(26):
        if (count1[i]!=count2[i]):
            return False
    return True

# test 1
is_anagram("racecar", "carrace")
# test 2
is_anagram("jar", "jam")