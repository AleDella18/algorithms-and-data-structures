from collections import deque


class TreeNode:

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
    
def levelOrder(root):
    # initialise the res
    res = []
    # set the queue
    q = deque()
    # checks if the root is not None
    if root!=None:
        q.append(root)
    # iterate inside the queue
    while q:
        # set add
        vals = []
        l = len(q)
        # iterate inside the queue
        for i in range(l):
            # pop from the head
            root = q.popleft()
            vals.append(root.val)
            if root.left!=None:
                q.append(root.left)
            if root.right!=None:
                q.append(root.right)
        res.append(vals)
    print(res)
    return


# setup
root=TreeNode(1,TreeNode(2,TreeNode(4),TreeNode(5)), TreeNode(3,TreeNode(6),TreeNode(7)))

# test1
levelOrder(root)     

# test2
levelOrder(TreeNode(1))

# test3
levelOrder(None)


    
