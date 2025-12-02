import queue

class TreeNode:

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
    

def invertTree(root):
    # initialize a queue
    q = queue.Queue()
    if root!=None:
        q.put(root)
    # iterate while the queue is empty
    while not q.empty():
        # pop the node
        tree = q.get()
        # invert the two tree
        tree.left,tree.right=tree.right,tree.left
        if tree.left != None:
            q.put(tree.left)
        if tree.right != None:
            q.put(tree.right)
    return root

# test 1

# Define the input tree
input_tree = TreeNode(1)
input_tree.left = TreeNode(2)
input_tree.right = TreeNode(3)
input_tree.left.left = TreeNode(4)
input_tree.left.right = TreeNode(5)

# Invert the tree
invertTree(input_tree)


# recursive solution to the invert tree problem
def recursiveInvertTree(root):
    # base case
    if root==None:
        return None
    # invert the tree
    root.left,root.right=root.right,root.left
    # left recursive call
    recursiveInvertTree(root.left)
    recursiveInvertTree(root.right)
    return root