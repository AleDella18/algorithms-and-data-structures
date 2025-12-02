import heapq

def swimInWater(grid):
    dir = [[0,-1],[0,1],[-1,0],[1,0]]
    minHeap = [[grid[0][0],(0,0)]]

    shortest = {}

    while minHeap:

        t,n = heapq.heappop(minHeap)
        if n in shortest:
            continue

        shortest[n]=t
        row,col = n[0],n[1]

        for r,c in dir:
            if row+r>=0 and row+r<len(grid) and col+c>=0 and col+c<len(grid[0]):
                if (row+r,col+c) not in shortest:
                    heapq.heappush(minHeap,[max(grid[row+r][col+c],t),(row+r,col+c)])
    
    print(shortest[(len(grid)-1,len(grid[0])-1)])
    return


# test 1
swimInWater([[0,1],[2,3]])

# test 2
swimInWater([[0,1,2,10],[9,14,4,13],[12,3,8,15],[11,5,7,6]])