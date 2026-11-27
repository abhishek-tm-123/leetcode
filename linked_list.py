class ListNode:
    def __init__(self,val=0,next=None):
        self.val=val
        self.next=next
        
    def __str__(self):
        return f"node: {self.val}"
        

def create_node(head,val):
    newnode = ListNode(val)
    
    if head is None:
        return newnode
    
    current = head
    
    while current.next:
        current = current.next
        
    current.next = newnode
    
    return head

def create_nodes(values:list[int]):
    if not values : return None
    
    head = None
    
    for i in values:
        head = create_node(head,i)
    
    return head

def print_listnodes(head):
    current = head
    while current:
        if current != head:
            print("->",end="")
        print(f"[{current.val}|{current.next}]",end="")
        current=current.next
    print("")    

if __name__ == "__main__":    
    head = None
    head = create_nodes([10,20,30])
    print_listnodes(head)




