from collections import deque

def plusOne(digits):
    for i in range(len(digits)-1,-1,-1):
        if digits[i]==9:
            digits[i]=0
        else:
            digits[i]+=1
            print(digits)
            return
    
    # the following two lines of code has time and space complexity
    # equal to O(1)
    digits = deque(digits)
    digits.appendleft(1)
    digits = list(digits)

    print(digits)
    return

# test 1
plusOne([1,2,3,4])

# test 2
plusOne([9,9,9])
