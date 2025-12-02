def maxArea(heights):
    l = len(heights)
    max = 0
    for i in range(l):
        for j in range(i+1,l):
            area = min(heights[i],heights[j])*(j-i)
            if (area>max):
                max = area
    return max


# test 1
maxArea([1,7,2,5,4,7,3,6])

# test 2
maxArea([2,2,2])