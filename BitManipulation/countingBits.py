def countBits(n):
    res = []
    for i in range(n+1):
        count = 0
        while i>0:
            if i & 1:
                count+=1
            i=i>>1
        res.append(count)
    print(res)
    return

#test 1
countBits(4)

# this solution is done in 0(nlogn), it can be solved in O(n), using dynamic prigramming
        