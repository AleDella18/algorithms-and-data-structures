def setZeroes(matrix):
    rowZero= False
    colZero = False
    for r in range(len(matrix)):
        for c in range(len(matrix[0])):

            if not matrix[r][c]:
                matrix[r][0] = 0
                matrix[0][c] = 0
                
                if not r:
                    rowZero = True
                
                if not c:
                    colZero = True
    
    for r in range(1,len(matrix)):
        if not matrix[r][0]:
            for c in range(len(matrix[0])):
                matrix[r][c]=0
    
    for c in range(1,len(matrix[0])):
        if not matrix[0][c]:
            for r in range(1,len(matrix)):
                matrix[r][c]=0
    
    if rowZero:
        for c in range(len(matrix[0])):
            matrix[0][c]=0
    
    if colZero:
        for r in range(len(matrix)):
            matrix[r][0]=0
    
    print(matrix)
    return

        

# test 1
setZeroes([[0,1],[1,1]])

# test 2
setZeroes([[1,2,3],[4,0,5],[6,7,8]])

# test 3
setZeroes([[0,0,0,5],[4,3,1,4],[0,1,1,4],[1,2,1,3],[0,0,1,1]])

# test 4
setZeroes([[1,2,3,4],[5,0,7,8],[0,10,11,12],[13,14,15,0]])