def spiralOrder(matrix):
        res = []
        left,right = 0,len(matrix[0])
        top, bottom = 0, len(matrix)

        while left<right and top<bottom:
                
                # topl to topr
                for i in range(left,right):
                        res.append(matrix[top][i])
                top+=1
                
                # topr to bottomr
                for i in range(top,bottom):
                        res.append(matrix[i][right-1])
                right-=1

                if not (left < right and top < bottom):
                    break

                # bottmr to bottoml
                for i in range(right-1,left-1,-1):
                        res.append(matrix[bottom-1][i])
                bottom-=1

                # bottoml to topl
                for i in range(bottom-1,top-1,-1):
                        res.append(matrix[i][left])

                left+=1
        
        print(res)
        return




# test 1
spiralOrder([[1,2],[3,4]])

# test 2
spiralOrder([[1,2,3],[4,5,6],[7,8,9]])

# test 3
spiralOrder([[1,2,3,4],[5,6,7,8],[9,10,11,12]])

# test 4
spiralOrder([[6,9,7]])