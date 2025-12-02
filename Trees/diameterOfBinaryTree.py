class TreeNode:

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def diameterOfBinaryTree(root):
    # initialise global variable diameter
    diameter = 0
    # write dfs
    def dfs(root):
        # take the global variable
        nonlocal diameter
        # check if the tree is None
        if not(root):
            return 0
        # result of left recursion
        left = dfs(root.left)
        #right recursion
        right = dfs(root.right)
        # update diameter
        diameter = max(diameter,left+right)
        # if we are at this point the max height is incremented by 1
        return 1+max(left,right)
    # call dfs
    dfs(root)
    return diameter