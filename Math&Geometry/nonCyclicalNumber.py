def sumSquareDigits(n):
    res = 0
    while n:
        res += (n%10)**2
        n=n//10
    
    return res

# Using the slow and fast pointer the time complexity is O(n)
# and the space complexity is O(1)

def isHappy(n):
    slow,fast=n,sumSquareDigits(n)

    while slow!=fast:
        fast=sumSquareDigits(fast)
        fast=sumSquareDigits(fast)
        slow=sumSquareDigits(slow)
    
    if slow==1:
        print("True")
        return
    print("False")
    return


# test 1
isHappy(100)

# test 2
isHappy(101)

