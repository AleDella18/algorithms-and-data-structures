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


def group_Anagrams(strs):
    res = []
    l = len(strs)
    for i in range(l):
        anagrams = []
        if (strs[i] != None):
            # add the given word in its list
            anagrams.append(strs[i])
            for j in range(i+1,l):
                # check if are anagrams
                if (strs[j]!=None and is_anagram(strs[i], strs[j])):
                    # add the anagram
                    anagrams.append(strs[j])
                    # set A[j] as already assigned
                    strs[j] = None
            # add the list of anagrams to result
            res.append(anagrams)
    return res


# test 1
group_Anagrams(["act","pots","tops","cat","stop","hat"])

# test 2
group_Anagrams(["x"])

# test 3
group_Anagrams([""])