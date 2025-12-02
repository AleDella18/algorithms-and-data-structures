class TreeNode:

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def isSameTree(p,q):
    # checks if both are None
    if not p and not q:
        return True
    # if both are not None and have the same value
    if p and q and p.val==q.val:
        left = isSameTree(p.left,q.left)
        right = isSameTree(p.right,q.right)
        return left and right
    else:
        return False

def isSubTree(root,subroot):
    # if subroot is empty
    if not subroot:
        return True
    # if root is empty
    if not root:
        return False
    if isSameTree(root,subroot):
        return True
    # if is not the same
    return isSubTree(root.left, subroot) or isSubTree(root.right, subroot) 