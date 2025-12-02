class ListNode:

    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    
    def reverseList(self, head):
        # set the prev to be None
        prev = None
        # set the curr Node to be the head
        curr = head
        # iterate inside the linked list and simply changes the pointers of
        # each node
        while curr:
            # save the next node
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        # return the new head of the linked list
        return prev