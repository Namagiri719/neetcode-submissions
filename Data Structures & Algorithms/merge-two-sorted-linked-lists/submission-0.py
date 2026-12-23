# Definition for singly-linked list.
class ListNode:
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        curr = list1
        curr2 = list2
        alist = []
        while curr:
            alist.append(curr.val)
            curr = curr.next
        while curr2:
            alist.append(curr2.val)
            curr2 = curr2.next
        alist.sort()

        dummy = ListNode()
        tail = dummy
        for val in alist:
            tail.next = ListNode(val)
            tail = tail.next

        return dummy.next