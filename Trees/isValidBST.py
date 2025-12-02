from collections import deque

class TreeNode:

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def isValidBST(root):
    # at the beginnig the root node is a valid BST hence its value must always be
    # between the two bounderies
    def dfs(root, leftbound, rightbound):
        # base case (every empty binary tree is a BST)
        if not root:
            return True
        # checks if invalid (if we meet a False once, then te result must always be false)
        if not(root.val>leftbound and root.val<rightbound):
            return False
        # update the boundaries going down (the lowest nodes will be called on the new boundaries)
        # moreover keep track that once we meet a false the result must always be false
        return dfs(root.left,leftbound,root.val) and dfs(root.right,root.val,rightbound)
    
    # call the helper function on root and initial bounds
    return dfs(root,float("-inf"), float("inf"))





