class Interval:
    def __init__(self, start, end):
        self.start = start
        self.end = end


def minMeetingRooms(intervals):
    times = []

    for interval in intervals:
        start, end = interval.start, interval.end
        times.append((start,1))
        times.append((end,-1))
    
    times.sort(key=lambda x: (x[0],x[1]))

    count = 0
    res = 0

    for t in times:
        count += t[1]
        res = max(res, count)

    print(res)
    return


# test 1
minMeetingRooms([Interval(0,40), Interval(5,15), Interval(15,20)])

# test 2
minMeetingRooms([Interval(4,9)])

# test 3
minMeetingRooms([Interval(0,10),Interval(1,3),Interval(2,6),Interval(5,8),
                 Interval(7,12), Interval(11,15), Interval(13,18), Interval(16,20),
                 Interval(19,25), Interval(24,30)])


# intervals=[(0,10),(1,3),(2,6),(5,8),(7,12),(11,15),(13,18),(16,20),(19,25),(24,30)]