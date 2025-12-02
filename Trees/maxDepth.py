import queue

class TreeNode:

    def __init__(self, value=0, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right
    

def maxDepth(root):
    # initialize queue
    q = queue.Queue()
    res = 0
    # checks if the tree is empty
    if root==None:
        return res
    # push first node to the queue (with associated is lenght):
    q.put((root, res))
    while not q.empty():
        # pop the current tree, with lenght from the queue
        node = q.get()
        # check its lenght
        if (node[1]+1>res):
            res = node[1]+1
        if (node[0].left != None):
            q.put((node[0].left, node[1]+1))
        if (node[0].right!=None):
            q.put((node[0].right, node[1]+1))
    return res
    

# test 1
tree = TreeNode(1,TreeNode(2),TreeNode(3,TreeNode(4)))
maxDepth(tree)

# look the recursive solution
def recursiveMaxDepth(root):
    if not root:
        return 0
    left = recursiveMaxDepth(root.left)
    right = recursiveMaxDepth(root.right)
    # plus one because we must increment the height 
    return 1+max(left,right)