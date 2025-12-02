from collections import deque

def exist(board, word):
    # intialise pointer to current word
    curr = 0

    row = len(board)
    col = len(board[0])

    # itarate inside the board
    for r in range(row):
        for c in range(col):
            # checks if match
            if board[r][c]==word[curr]:
                # initialise a queue
                q = deque([(r,c,None,None)])
                while q and curr<len(word):
                    curr+=1
                    if (curr<len(word)):
                        l = len(q)

                        for i in range(l):
                            rc = q.popleft()
                            cr = rc[0]
                            cc = rc[1]
                            rp = rc[2]
                            cp = rc[3]

                            # checks up
                            if cr > 0 and (cr-1!= rp or cc!=cp) and board[cr-1][cc]==word[curr]:
                                q.append((cr-1,cc,cr,cc))
                            # checks down
                            if cr < row-1 and (cr+1!=rp or cc!=cp) and board[cr+1][cc]==word[curr]:
                                q.append((cr+1,cc,cr,cc))
                    
                            # checks left
                            if cc > 0 and (cr!=rp or cc-1!=cp) and board[cr][cc-1]==word[curr]:
                                q.append((cr,cc-1,cr,cc))
                    
                            # checks right
                            if cc < col-1 and (cr!=rp or cc+1!=cp) and board[cr][cc+1]==word[curr]:
                                q.append((cr,cc+1,cr,cc))
                
                if curr==len(word):
                    print("true")
                    return
                curr = 0
    print("false")
    return
                


# test 1

exist([
  ["A","B","C","D"],
  ["S","A","A","T"],
  ["A","C","A","E"]],
  "BAT")

# test 2
exist([
  ["A","B","C","D"],
  ["S","A","A","T"],
  ["A","C","A","E"]],
"CAT")