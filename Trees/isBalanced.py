class TreeNode:

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
    

def isBalanced(root):
    # iterate over the tree
    def dfs(root):
        # base case
        if not root:
            # the tuple keeps tracks of the balanced and height of the current tree
            return [True,0]
        # left iteration
        left = dfs(root.left)
        right = dfs(root.right)
        # update the balanced of the current tree
        balanced = left[0] and right[0] and abs(left[1]-right[1])<=1
        # update the max height of the current tree
        return [balanced, 1+max(left[1],right[1])]
    return dfs(root)[0]