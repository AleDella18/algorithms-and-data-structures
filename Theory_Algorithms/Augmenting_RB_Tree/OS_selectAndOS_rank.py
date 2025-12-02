# class for an order-statistic tree (that is a red-black tree with additional information)
class TreeNode:

    # constructor of a red-black tree
    def __init__(self, color, key=0, size=1, left=None, right=None, p=None):
        self.key = key
        self.color = color
        self.p = p
        self.left = left
        self.right = right
        # size expresses the size (numebr of nodes) of the subtree rooted at self (this nodes)
        self.size = size
    


    # retrive the ith smallest node in the tree 
    # (hence the node that in an in order traversal of the tree has position i(i.e., rank i))
    def OS_select(self, i):
        # make a copy of the current tree
        x = self
        # computes the rank of the current node
        # (i.e., the siz of its left subtree plus itself)
        r = 1
        # checks if its left tree exists
        if x.left:
            r += x.left.size

        # iterate untile the rank is different form i
        while r != i:

            # checks if i < r 
            # (this means that the element we want to find is in the left subtree)
            if i < r:
                # go to the left subtree
                x = x.left
            
            # i > r
            # then the ith smallest element for sure must be on the right subtree 
            else:
                # go the the right subtree
                x = x.right
                # set i to i-r 
                # (for this subtree now finding the ith smallest element mean find the (i-r)th smallest element)
                i -=r
            
            # compute the new rank of the node
            r = 1
            # checks if its left subtree exists
            if x.left:
                r+= x.left.size

        
        # print the ith smallest node
        print(x.key)
        return
    



    # computes the rank of a node in the given tree
    def OS_rank(self,x):
        # retrive copy of y
        y = x
        # retrive the rank of y (in the subtree rooted at y)
        r = 1
        # checks if it has a left children
        if y.left:
            r += y.left.size
        
        # iterate untile we reach the root of the desired subtree w.r.t 
        # the rank of T is computed

        while y != self:
            
            # checks if y is the right parent of its parent,
            # then we must increment the rank of y by the one of its 
            # parent
            if y.p.right == y:
                # increment the rank
                r += 1
                if y.p.left:
                    r+= y.p.left.size
            
            y = y.p
        

        print(r)
        return

    

# build the red-black tree where to test OS_select (the tree is built bottom up)
A = TreeNode('B', 2, 1)
D = TreeNode('B', 7, 1)
H = TreeNode('R', 10, 1)
Q = TreeNode('R', 19, 1)
F = TreeNode('B', 3, 3, D, H)
C = TreeNode('R', 5, 5, A, F)
P = TreeNode('B', 18, 2, None, Q)
M = TreeNode('B', 12, 8, C, P)

# Establish parent relationships 
A.p = C
D.p = F
H.p = F
F.p = C
C.p = M
Q.p = P
P.p = M



# tests on OS_select
M.OS_select(5)
M.OS_select(3)


# test OS_rank
M.OS_rank(F)
M.OS_rank(Q)
M.OS_rank(H)


