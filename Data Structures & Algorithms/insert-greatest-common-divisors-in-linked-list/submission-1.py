# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        def gcd(a,b):
            while b > 0:
                a, b = b, a%b
            return a
        
        while curr and curr.next:
            newVal = gcd(curr.val, curr.next.val)
            newNode = ListNode(newVal, curr.next)
            curr.next = newNode
            curr = curr.next.next

        return head
