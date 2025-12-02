def isPalindrom(s):
    l = len(s)
    begin = 0
    end = l-1
    while (begin <= end):
        char1 = s[begin].lower()
        char2 = s[end].lower()
        if ((not(ord('a')<=ord(char1)<=ord('z')) or not(ord('a')<=ord(char2)<=ord('z'))) and not(char1.isdigit()) and not(char2.isdigit())):
            if (not(ord('a')<=ord(char1)<=ord('z'))):
                begin+=1
            if (not(ord('a')<=ord(char2)<=ord('z'))):
                end-=1
        else:
            if (char1!= char2):
                return False
            else:
                begin+=1
                end-=1
    return True

#test 1
assert(isPalindrom("Was it a car or a cat I saw?"))

#test 2
assert(not(isPalindrom("tab a cat")))

#test 3
assert(not(isPalindrom("0P")))