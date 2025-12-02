class ListNode:

    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    

    def hasCycle(self,head):
        curr = head
        # marker to visit
        visited = float('-inf')
        while curr:
            # checks if there is a cycle
            if (curr.val == visited):
                return True
            curr.val = visited
            curr=curr.next
        return False
    

    # solution with slow and fast pointer (if there isn't a cycle the slow pointer
    # will never reach the fast pointer)
    def revisitedHasCycle(self,head):
        slow,fast = head,head
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
            if (fast==slow):
                return True
        return False