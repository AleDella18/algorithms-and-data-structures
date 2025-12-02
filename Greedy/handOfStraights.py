import heapq


def isNStraightHand(hand, groupSize):
    if len(hand)%groupSize:
        print("False")
        return
    
    count = {}
    for n in hand:
        count[n] = 1+count.get(n,0)
    
    minHeap = list(count.keys())
    heapq.heapify(minHeap)

    while minHeap:

        for i in range(minHeap[0], minHeap[0]+groupSize):

            if i not in count:
                print("False")
                return
            
            count[i]-=1
            if not count[i]:

                if i!= minHeap[0]:
                    print("False")
                    return
                
                heapq.heappop(minHeap)
    
    print("True")
    return




# test 1
isNStraightHand([1,2,4,2,3,5,3,4],4)

# test 2
isNStraightHand([1,2,3,3,4,5,6,7],4)


# CODE COMPLEXITY   
# The complexity of this code is O(nlogn), since the retrive the min value from a min heap
# and rearrange the min heap costs O(logn)