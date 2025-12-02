# Interval Tree class
class IntervalTreeNode:

    def __init__(self, color, key, interval, maxH, left=None, right=None, p=None):
        self.color = color
        self.key = key   # the low endpoint of the interval in the node
        self.interval = interval # the interval stored in node
        self.maxH = maxH # the maximum value of any high endpoint of the the nodes that belogns to current subtree
        self.left = left
        self.right = right
        self.p = p
    

    # return the nodes which interval overlaps the given interval, None otherwise
    # the complexity is O(logn), since the red-balck trees are balanced 
    # and the exporation top-down costs, at most, the height of the tree (that is O(logn))
    def interval_search(self, i):
        # make a copy of the root
        x = self
        
        # iterate untile the node is not null and the interval of x does not intersect i
        while x and (x.key>i[1] or x.interval[1]<i[0]):

            # checks if go left (it has a max bigger than low endpoint of the interval and contains smaller endpoints)
            if x.left and x.left.maxH>=i[0]:
                # go left
                x = x.left
            
            else:
                # go right 
                x = x.right
        
        # checks if the node is not null
        if x:
            print(x.interval)
            return
        
        print(x)




# build the interval tree
A = IntervalTreeNode('R', 0, [0,3], 3)
B = IntervalTreeNode('R', 6, [6,10], 10)
C = IntervalTreeNode('R', 19, [19,20], 20)
D = IntervalTreeNode('B', 5, [5,8], 10, A, B)
E = IntervalTreeNode('B', 15, [15,23], 23)
F = IntervalTreeNode('B', 17, [17,19], 20, None, C)
G = IntervalTreeNode('B', 26, [26,26], 26)
H = IntervalTreeNode('R', 8, [8,9], 23, D, E)
I = IntervalTreeNode('R', 25, [25,30], 30, F, G)
L = IntervalTreeNode('B', 16, [16,21], 30, H, I)


# build the parent relationships
A.p = D
B.p = D
C.p = F
D.p = H
E.p = H
F.p = I
G.p = I
H.p = L
I.p = L

# test 1
L.interval_search([22,25])
L.interval_search([11, 14])
I.interval_search([20,21])
L.interval_search([1,4])
L.interval_search([35,40])
        