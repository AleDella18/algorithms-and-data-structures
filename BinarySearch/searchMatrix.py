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
            return m
    return -1



def searchMatrix(matrix, target):
    m = len(matrix)
    for i in range(m):
        if (search(matrix[i],target)!=-1):
            return True
    return False



# test 1
searchMatrix([[1,2,4,8],[10,11,12,13],[14,20,30,40]],10)

# test 2
searchMatrix([[1,2,4,8],[10,11,12,13],[14,20,30,40]],15)




# OBSERVATION
# To solve this problem with O(m*n) we can use binarysearch to select the valid row
# and than perform binarysearch on the selected row.