from collections import deque



class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self,word):
        curr = self.root

        for c in word:
            if c not in curr.children:
                curr.children[c]= TrieNode()
            curr=curr.children[c]
        
        curr.end=True


def findWords(board,words):
    trie = Trie()

    for word in words:
        trie.insert(word)
    
    q=deque()
    dirs = [[0,-1],[0,1],[-1,0],[1,0]]
    res = []

    for r in range(len(board)):
        for c in range(len(board[0])):

            if board[r][c] in trie.root.children:
                node = trie.root.children[board[r][c]]
                visit = set()
                visit.add((r,c))
                q.append(([r,c,node],board[r][c],visit))

                while q:
                    first,cword,explored = q.popleft()
                    r1,c1,node = first[0],first[1],first[2]

                    if node.end and cword not in res:
                            res.append(cword)

                    for row,col in dirs:
                        if r1+row>=0 and r1+row<len(board) and c1+col>=0 and c1+col<len(board[0]) and (r1+row,c1+col) not in explored:
                            if board[r1+row][c1+col] in node.children:
                                exp = explored.copy()
                                exp.add((r1+row,c1+col))
                                q.append(([r1+row,c1+col,node.children[board[r1+row][c1+col]]],cword+board[r1+row][c1+col],exp))

    
    print(res)
    return




# test 1
findWords([["a","b","c","d"],["s","a","a","t"],["a","c","k","e"],["a","c","d","n"]],["bat","cat","back","backend","stack"])

# test 2
findWords([["x","o"],["x","o"]],["xoxo"])              

# test 3
findWords([["o","a","b","n"],["o","t","a","e"],["a","h","k","r"],["a","f","l","v"]],["oa","oaa"])
    
# test 4
findWords([["a","a"],["a","a"]],["aaaaa"])

# test 5
findWords([["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]],["oath","pea","eat","rain","hklf","hf"])
