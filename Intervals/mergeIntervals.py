def merge(intervals):
    intervals.sort(key=lambda pair:pair[0])
    res = [intervals[0]]

    for start, end in intervals:
        currEnd = res[-1][1]

        if start <= currEnd:
            res[-1][1] = max(currEnd, end)

        else:
            res.append([start,end])
    
    print(res)
    return


# test 1
merge([[1,3],[1,5],[6,7]])

# test 2
merge([[1,2],[2,3]])
