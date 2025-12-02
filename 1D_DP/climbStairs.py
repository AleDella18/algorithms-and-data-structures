# 1D DP with bottom up approach (tabulation)
def climbStairs(n):
    n1,n2=0,1

    for i in range(1,n+1):
        tmp = n2
        n2 += n1
        n1 = tmp
    
    print(n2)
    return


# test 1
climbStairs(2)

# test 2
climbStairs(3)

# test 4
climbStairs(5)
