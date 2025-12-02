def twoSum(numbers, target):
    l = len(numbers)
    begin = 0
    end = l-1
    res = []
    while (begin<end):
        sum = numbers[begin]+numbers[end]
        if (sum>target):
            end-=1
        elif(sum<target):
            begin+=1
        else:
            res.append(begin+1)
            res.append(end+1)
            return res
    return
