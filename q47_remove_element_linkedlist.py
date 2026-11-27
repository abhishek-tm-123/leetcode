from linked_list import ListNode,create_nodes,print_listnodes
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        dummy = ListNode()
        tail = dummy
        
        while head:
            if head.val != val:
                tail.next = head
                tail=tail.next
                
            head = head.next
            
        tail.next=None
        
        return dummy.next
    
sol = Solution()

removed_list = sol.removeElements(head=create_nodes([1,2,3,4,5,4,6,4,5]),val=4)

print_listnodes(removed_list)