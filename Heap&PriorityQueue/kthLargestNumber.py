# we can solve this problem implementig the quick select algorithm, that, on average 
# means that the pivot is always in the middle, runs in O(n).
# Since n+n/2+n/4+... is a series that converges to 2n

def kthLargestNumber(nums,k):
    # the kth largest number (in a sorted list) will always be at position
    # len(nums)-k, hence it is convenient to reassing k
    k=len(nums)-k
    # implement quickSelect
    def quickSelect(l,r):
        # initialize the p pointer and the pivot element (that is always the right most element)
        p,pivot=l,nums[r]
        # partition the list
        for i in range(l,r):
            # checks if to swap
            if nums[i]<=pivot:
                #place nums[i] in the partition that is less than the pivot
                nums[i],nums[p]=nums[p],nums[i]
                # increment the pointer (next position available)
                p+=1
        # put the pivot in its correct position
        nums[p],nums[r]=nums[r],nums[p]
        if p>k:
            quickSelect(l,p-1)
        elif p<k:
            quickSelect(p+1,r)
        else:
            return nums[p]
    return quickSelect(0,len(nums)-1)

# test1
kthLargestNumber([2,3,1,5,4],2)

# test2
kthLargestNumber([2,3,1,1,5,5,4],3)

# test3
kthLargestNumber([3,2,1,5,6,4],2)