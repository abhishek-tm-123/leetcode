from linked_list import ListNode ,create_nodes,print_listnodes
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev,curr = None,head
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        
        return prev
    
a=create_nodes([10,20,30])

print_listnodes(a)


sol = Solution()
rev_a=sol.reverseList(a)


print_listnodes(rev_a)