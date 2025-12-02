import heapq

class KthLargestNumber:

    def __init__(self, k, nums):
        self.k = k
        self.minheap = nums
        # change the list into minheap
        heapq.heapify(self.minheap)
        # since minheap can have more than k element and we want 
        # to retrive the kth smallest number in 0(1), keep only the 
        # kth biggest number in the heap
        while len(self.minheap)>k:
            # pop the numbers that will never be the kth smallest
            heapq.heappop(self.minheap)
    

    def add(self, val):
        # push the val into the minheap
        heapq.heappush(self.minheap,val)
        # if there are more than k elements
        if len(self.minheap)>self.k:
            # popthe numeber that will never be the kth smallest
            heapq.heappop(self.minheap)
        return self.minheap[0]