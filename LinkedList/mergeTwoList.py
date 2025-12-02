class ListNode:

    def __init__(self, val=0, next=None):
        self.val=val
        self.next=next
    
    def mergeTwoList(list1,list2):
        # create a new linked list
        res = node = ListNode()
        # iterate while at list one list ends
        while(list1 and list2):
            if (list1.val<=list2.val):
                node.next = list1
                list1=list1.next
            else:
                node.next = list2
                list2=list2.next
            node=node.next
        # points to the non empty list
        node.next = list1 or list2
        # in order to skip the desfault value
        return res.next