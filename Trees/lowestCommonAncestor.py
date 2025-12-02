class TreeNode:

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def lowestCommonAncestor(root,p,q):
        while True:
            # checks if go left
            if root.val>p.val and root.val>q.val:
                root=root.left
            # checks if go right
            elif root.val<p.val and root.val<q.val:
                 root=root.right
            else:
                print(root.val)
                return
            


root = TreeNode(5,TreeNode(3,TreeNode(1,None,TreeNode(2)),TreeNode(4)),TreeNode(8,TreeNode(7),TreeNode(9)))

# test 1
lowestCommonAncestor(root,TreeNode(3),TreeNode(8))

# test2
lowestCommonAncestor(root,TreeNode(3),TreeNode(4))

# test3
lowestCommonAncestor(TreeNode(2,None,1), TreeNode(1), TreeNode(2))
