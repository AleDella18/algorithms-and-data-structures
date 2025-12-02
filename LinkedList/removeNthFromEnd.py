class ListNode:

    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    

    def removeNthFromEnd(self,head,n):
        nodes = 0
        curr = head
        # retrive the number of nodes of the linked list
        while curr:
            nodes+=1
            curr=curr.next
        # node to eliminate
        toeliminate = nodes-n
        # reset the head and set the prev to be None
        curr,prev = head,None
        # iterate util match the node to eliminate
        while toeliminate>0:
            prev = curr
            curr=curr.next
            toeliminate-=1
        if (prev!=None):
            prev.next = curr.next
        else:
            head=curr.next
        return head