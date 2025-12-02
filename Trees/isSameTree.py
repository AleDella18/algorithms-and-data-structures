class TreeNode:

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.rigth = right
    
def isSameTree(p,q):
    # if both the two nodes are nodes
    if not p and not q:
        return True
    # if both nodes are the same and not leaf
    if p and q and p.val==q.val:
        left = isSameTree(p.left,q.left)
        right = isSameTree(p.right,q.right)
        return left and right
    # if none of the above conditions is satisfied it means that is unbalanced
    else:
        return False
