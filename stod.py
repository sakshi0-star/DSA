class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None   


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        new_node = Node(data)

        if not self.head:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node

    
    def convert_sll_to_dll(self):
        
        temp = self.head
        while temp:
            temp = temp.next

        
        prev = None
        curr = self.head

        while curr:
            curr.prev = prev
            prev = curr
            curr = curr.next

    def display_dll(self):
        temp = self.head
        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next
        print("None")


    
ll = LinkedList()
ll.insert_at_end(1)
ll.insert_at_end(2)
ll.insert_at_end(3)
ll.insert_at_end(4)

ll.convert_sll_to_dll()
ll.display_dll()