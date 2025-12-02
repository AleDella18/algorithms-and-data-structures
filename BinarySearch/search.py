def search(nums, target):
    end = len(nums)-1
    begin = 0
    while(begin<=end):
        m = (begin+end)//2
        if (nums[m]>target):
            end = m-1
        elif (nums[m]<target):
            begin = m+1
        else:
            print(m)
            return
    print(-1)


# test1
search([-1,0,2,4,6,8],4)

# test2
search([-1,0,2,4,6,8],3)