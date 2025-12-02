class TreeNode:

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def buildTree(preorder, inorder):
    # base case: one of the list is empty
    if not preorder or not inorder:
        return None
    # build the tree with current root (the root is the first entry from preorder)
    root = TreeNode(preorder[0])
    # we need to finf the list of nodes that belogns to left subtree and right subtree
    # to do that we need to find the index of preorder[0] into inorder (this gives the number of nodes in left subtree)
    mid = inorder.index(preorder[0])
    # recursivly construct left tree
    root.left = buildTree(preorder[1:mid+1],inorder[:mid])
    root.right = buildTree(preorder[mid+1:], inorder[mid+1:])
    return root
