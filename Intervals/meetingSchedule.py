class Interval:
    def __init__(self, start, end):
        self.start = start
        self.end = end


def canAttendMeetings(intervals):
    intervals.sort(key=lambda i:i.start)

    for i in range(1,len(intervals)):
        if intervals[i].start < intervals[i-1].end:
            print("False")
            return
    
    print("True")
    return



# test 1
canAttendMeetings([Interval(0,30),Interval(5,10),Interval(15,20)])

# test 2
canAttendMeetings([Interval(5,8),Interval(9,15)])