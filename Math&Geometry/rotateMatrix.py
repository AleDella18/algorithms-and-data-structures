def rotate(matrix):
    l,r = 0, len(matrix)-1

    while l<r:

        # itarate the nums of col in the square matrix:
        for i in range(r-l):
            top,bottom = l,r

            # save topLeft
            topLeft = matrix[top][l+i]

            # move bottom left to top left
            matrix[top][l+i]=matrix[bottom-i][l]

            # movet bottom right to bottom left
            matrix[bottom-i][l]=matrix[bottom][r-i]

            # move top right to bottom right
            matrix[bottom][r-i]=matrix[top+i][r]

            # move topleft to topright
            matrix[top+i][r]=topLeft
        
        l+=1
        r-=1

    print(matrix)
    return



# test 1
rotate([[1,2],[3,4]])


# test 2
rotate([[1,2,3],[4,5,6],[7,8,9]])

# test 3
rotate([[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]])

