from collections import deque

def longestIncreasingPath(matrix):
    dp = [[0]*len(matrix[0]) for _ in range(len(matrix))]
    directions = [[0,-1],[0,1],[-1,0],[1,0]]
    res = 1

    for r in range(len(matrix)):
        for c in range(len(matrix[0])):

            # checks if not already visited
            if not dp[r][c]:

                q = deque()
                q.append((r,c))
                dp[r][c]=1

                while q:
                    r1,c1 = q.popleft()


                    for row,col in directions:
                        if r1+row<len(matrix) and c1+col<len(matrix[0]) and r1+row>=0 and c1+col>=0:

                            if matrix[r1][c1]<matrix[r1+row][c1+col]:

                                if not dp[r1+row][c1+col]:
                                    dp[r1+row][c1+col]=1+dp[r1][c1]
                                
                                else:
                                    dp[r1+row][c1+col]=max(1+dp[r1][c1],dp[r1+row][c1+col])
                                
                                q.append((r1+row,c1+col))
    
    for r in range(len(matrix)):
        for c in range(len(matrix[0])):
            res = max(res,dp[r][c])
    
    print(res)
    return
    

# test 1
longestIncreasingPath([[5,5,3],[2,3,6],[1,1,1]])

# test 2
longestIncreasingPath([[1,2,3],[2,1,4],[7,6,5]])

# test 3
longestIncreasingPath([[7,8,9],[9,7,6],[7,2,3]])

        








