class ListNode:

    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    
    def reverseList(self, head):
        # find the half of the linked list
        slow, fast = head, head.next
        # iterate util fast reaches the tail (the list is even) or it becomes None (the list is odd)
        while (fast and fast.next):
            # increment slow by one
            slow=slow.next
            # increment fast by two
            fast=fast.next.next
        # reverse the second part of the linked list
        second = slow.next
        prev = slow.next = None
        while second:
            temp = second.next
            second.next = prev
            prev = second
            second = temp
        # retrive the tail of both list
        first,second = head,prev
        while second:
            # save the next of both first and sencod
            tmp1,tmp2 = first.next,second.next
            first.next = second
            second.next = tmp1
            first,second = tmp1,tmp2
        return head

    


    # test 1
    # Create the linked list 1 -> 2 -> 3 -> 4
head = ListNode(1, ListNode(2, ListNode(3, ListNode(4))))

# Reorder the list
ListNode().reorderList(head)