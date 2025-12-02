def reverseBits(n):
    res = 0
    for i in range(31,-1,-1):
        res+=2**i*(n&1)
        n=n>>1
    print(res)
    return

# test 1
reverseBits(21)

# test 2
reverseBits(43261596)