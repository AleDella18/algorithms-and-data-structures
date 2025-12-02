class Node:

    def __init__(self, x=0, next=None, random=None):
        self.val = x
        self.next = next
        self.random = random
    
    
    def copyRandomList(self, head):
        # create a has Map that for each node, contains a Node with its value
        # initialise to None in case the next Node is not Null
        NodeToCopy = {None:None}
        curr = head
        # initialize the hash map
        while curr:
            NodeToCopy[curr] = Node(curr.val)
            curr=curr.next
        # add the linkes to the copied Node
        curr = head
        while curr:
            # set the next of the curr copy
            NodeToCopy[curr].next = NodeToCopy[curr.next]
            # set the random
            NodeToCopy[curr].random = NodeToCopy[curr.random]
            curr=curr.next
        return NodeToCopy[head]

