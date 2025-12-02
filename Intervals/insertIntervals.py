def insert(intervals,newInterval):
    res = []

    for i in range(len(intervals)):
        if intervals[i][0] < newInterval[0] and intervals[i][1] < newInterval[0]:
            res.append(intervals[i])
        
        elif intervals[i][0] > newInterval[1]:
            res.append(newInterval)
            print(res+intervals[i:])
            return
        
        else:
            newInterval[0] = min(newInterval[0], intervals[i][0])
            newInterval[1] = max(newInterval[1],intervals[i][1])
    
    res.append(newInterval)
    print(res)
    return


# test 1
insert([[1,3],[4,6]],[2,5])

# test 2
insert([[1,2],[3,5],[9,10]],[6,7])
