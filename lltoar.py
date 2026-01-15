class Node:
    def  __init__(self,data):
        self.data = data
        self.next = None
def LinkedList_to_array(head):
    curr = head
    arr = []
    while curr is not None:
        arr.append(curr.data)
        curr = curr.next
    return arr
head = Node(1)
head.next = Node(2)
head.next.next = Node(3)

arr = LinkedList_to_array(head)
print(arr)

