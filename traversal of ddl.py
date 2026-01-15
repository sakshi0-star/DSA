class Node:
    def __init__(self, data):
        self.prev = None
        self.data = data
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    # Insert at end (for testing)
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node
        new_node.prev = temp
     # ✅ Forward Traversal
    def forward_traversal(self):
        temp = self.head
        print("Forward Traversal:", end=" ")
        while temp:
            print(temp.data, end=" ")
            temp = temp.next
        print()

    
    
    # Backward Traversal
    def backward_traversal(self):
        temp = self.head

        # Go to last node
        if temp is None:
            return

        while temp.next:
            temp = temp.next

        print("Backward Traversal:", end=" ")
        while temp:
            print(temp.data, end=" ")
            temp = temp.prev
        print()
    # Delete a node by value
    def delete_node(self, key):
        temp = self.head

        # If list is empty
        if temp is None:
            print("List is empty")
            return

        # If head node is to be deleted
        if temp.data == key:
            self.head = temp.next
            if self.head:
                self.head.prev = None
            print(f"{key} deleted")
            return

        # Search for the node
        while temp:
            if temp.data == key:
                break
            temp = temp.next

        # If node not found
        if temp is None:
            print("Node not found")
            return

        # If node is last
        if temp.next is None:
            temp.prev.next = None
        else:
            temp.prev.next = temp.next
            temp.next.prev = temp.prev

        print(f"{key} deleted")
dll = DoublyLinkedList()
dll.insert_end(90)
dll.insert_end(80)
dll.insert_end(262)
dll.delete_node(80)
print("backward traversal")
dll.backward_traversal()

print("forwaard traversal")
dll.forward_traversal()