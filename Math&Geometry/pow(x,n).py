def myPow(x,n):
    e = abs(n)
    res = 1

    for _ in range(e):
        res = res*x

    if n<0:
        print(str(1/res))
        return
    
    print(res)
    return


# test 1
myPow(2.00000,5)

# test 2
myPow(1.10000,10)

# test 3
myPow(2.00000,-3)

# test 4
myPow(5,0)