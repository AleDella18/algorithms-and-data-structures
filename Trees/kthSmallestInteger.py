from collections import deque

class TreeNode:

    def __init__(self, val=0, left=None, right=None):
        self.val=val
        self.left=left
        self.right=right
    
def kthSmallest(root,k):
    # implement a stack
    stack = []
    vals = []
    # append the first elem to the stack
    stack.append(root)
    root=root.left
    # iterate until the stack is empty
    while stack or root:
        # iterate while we can't no more go left
        while root:
            stack.append(root)
            root=root.left
        root = stack.pop()
        vals.append(root.val)
        root=root.right
    return vals[k-1]



# setup
root = TreeNode(4,TreeNode(3,TreeNode(2)),TreeNode(5))

# test1
kthSmallest(root,4)

# test2
kthSmallest(TreeNode(2,TreeNode(1),TreeNode(3)),1)
