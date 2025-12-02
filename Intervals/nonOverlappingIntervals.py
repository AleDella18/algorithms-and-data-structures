def eraseOverlapIntervals(intervals):
    intervals.sort()
    lastEnd = intervals[0][1]
    res = 0

    for i in range(1,len(intervals)):

        if intervals[i][0]<lastEnd:
            lastEnd = min(lastEnd,intervals[i][1])
            res +=1
        
        else:
            lastEnd= intervals[i][1]
    
    print(res)
    return


# test 1
eraseOverlapIntervals([[1,2],[2,4],[1,4]])

# test 2
eraseOverlapIntervals([[1,2],[2,4]])

