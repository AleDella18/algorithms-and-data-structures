import string

def checkInclusion(s1,s2):
    count1 = {letter:0 for letter in string.ascii_lowercase}
    for i in range(len(s1)):
        count1[s1[i]]+=1
    
    shallowcpy = count1.copy()

    for i in range(len(s2)):
        shallowcpy[s2[i]]-=1
        if count1[s2[i]] > 0 and shallowcpy[s2[i]]<0 and i>0 and s2[i-1]!=s2[i]:
            shallowcpy[s2[i]]+=1

        if shallowcpy[s2[i]]>=0:
            if set(shallowcpy.values())=={0}:
                print("True")
                return
        else:
            shallowcpy = count1.copy()
    
    print("False")
    return


# test 1
checkInclusion("abc","lecabee")

# test 2
checkInclusion("abc", "lecaabee")

# test 3
checkInclusion("adc","dcda")




