from collections import deque

class TreeNode:

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def countGoodNodes(root):
    # initialise the res
    count = 0
    if not root:
        return count
    q = deque([root])
    count +=1
    while q:
        root = q.popleft()
        if root.left:
            if root.left.val>=root.val:
                count+=1
            else:
                # always keep track of the max
                root.left.val = root.val
            q.append(root.left)
        if root.right:
            if root.right.val>=root.val:
                count+=1
            else:
                # always keep track of the max
                root.right.val = root.val
            q.append(root.right)
    return count


# setup

root = TreeNode(2,TreeNode(1,TreeNode(3),None),TreeNode(1,TreeNode(1),TreeNode(5)))

# test1
countGoodNodes(root)

# test2
countGoodNodes(TreeNode(1,TreeNode(2,TreeNode(3),TreeNode(4)),TreeNode(-1)))


# recursive solution
def recursiveCountGood(root):
    # implement dfs
    def dfs(root, maxval):
        #base case
        if not root:
            return 0
        res = 1 if root.val>=maxval else 0
        maxval = (root.val,maxval)
        res+= dfs(root, maxval)
        res+= dfs(root,maxval)
        return res
    return dfs(root,root.val)