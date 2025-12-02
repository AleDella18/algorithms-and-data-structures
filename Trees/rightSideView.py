from collections import deque

class TreeNode:

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def rightSideView(root):
    res = []
    if not root:
        return res
    q = deque()
    q.append(root)
    while q:
        l = len(q)
        for i in range(l):
            root = q.popleft()
            if i==l-1:
                res.append(root.val)
            if root.left != None:
                q.append(root.left)
            if root.right != None:
                q.append(root.right)
    print(res)
    return


# setup
root = TreeNode(1,TreeNode(2,None,TreeNode(3)),TreeNode(4))

# test 1
rightSideView(root)

