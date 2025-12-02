class ListNode:

    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    
    
    def addTwoNumbers(l1,l2):
        # create new linked list
        head = curr = ListNode()
        # set the carry 
        carry = 0
        while l1 or l2 or carry:
            # set the values in the two linked list
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0
            # compute the total value
            tot = v1+v2+carry
            # set correct value
            curr.next = ListNode(tot%10)
            # set the new carry
            carry = tot//10
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
            curr=curr.next
        return head.next




        
        