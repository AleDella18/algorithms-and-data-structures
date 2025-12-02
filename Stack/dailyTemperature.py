def dailyTemperatures(temperatures):
    l = len(temperatures)
    res = [0]*l
    for i in range(l):
        for j in range(i+1,l):
            if (temperatures[j]>temperatures[i]):
                res[i] = j-i
                break
    return res

# test 1
dailyTemperatures([30,38,30,36,35,40,28])

# test 2
dailyTemperatures([22,21,20])