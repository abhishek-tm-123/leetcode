from linked_list import ListNode,create_nodes

class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        slow,fast = head,head
        
        while fast and fast.next:
            slow = slow.next
            fast=fast.next.next
            
        return slow
    
head = create_nodes([1,2,3,4,5,6])

sol = Solution()
print(sol.middleNode(head=head))