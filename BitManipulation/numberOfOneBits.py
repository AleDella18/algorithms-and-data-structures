def hammingWeight(n):
    count = 0
    while n>0:
        # since every number AND with 1 gives 1 or 0
        if n & 1:
            count+=1
        n = n>>1 # is the same of n//2
    print(count)
    return

# test 1
hammingWeight(23)
