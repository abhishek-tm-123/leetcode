from linked_list import ListNode,create_nodes,print_listnodes

class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        
        # middle point
        slow,fast = head,head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
            
        print_listnodes(slow)
        
        # reverse afetr middle
        prev = None
        while slow:
            nxt = slow.next
            slow.next = prev
            prev = slow
            slow = nxt
        print_listnodes(prev)
        
        print_listnodes(head)

        while prev:
            if head.val != prev.val:
                return False
            head = head.next
            prev = prev.next
            
        
        return True
    
sol = Solution()
print(sol.isPalindrome(head=create_nodes([1,2,2,3,1])))