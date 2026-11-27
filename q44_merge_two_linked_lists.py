from linked_list import ListNode,create_nodes,print_listnodes

class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        dummy = ListNode()
        tail = dummy
        
        while list1 and list2:
            if list1.val < list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
            
        if list1:
            tail.next = list1
        elif list2:
            tail.next = list2
            
        return dummy.next
    
sol = Solution()
merge_list_head = sol.mergeTwoLists(create_nodes([1,2,4]),create_nodes([1,3,4]))

print_listnodes(merge_list_head)