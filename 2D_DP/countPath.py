def uniquePaths(m,n):
    prevRow =[0]*n

    for r in range(m-1,-1,-1):
        currRow=[0]*n
        currRow[n-1]= 1

        for c in range(n-2,-1,-1):
            currRow[c] = currRow[c+1]+prevRow[c]

        prevRow = currRow
    
    print(currRow[0])


# test 1
uniquePaths(3,6)

# test 2
uniquePaths(3,3)
    