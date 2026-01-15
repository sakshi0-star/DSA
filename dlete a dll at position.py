class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    # Insert at end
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

    # Delete at given position (1-based)
    def delete_at_pos(self, pos):
        if self.head is None:
            return

        # Case 1: delete head
        if pos == 1:
            self.head = self.head.next
            if self.head:
                self.head.prev = None
            return

        curr = self.head
        count = 1

        while curr and count < pos:
            curr = curr.next
            count += 1

        # Invalid position
        if curr is None:
            return

        # Case 2: middle or last
        if curr.next:
            curr.next.prev = curr.prev

        if curr.prev:
            curr.prev.next = curr.next

    # Traverse list
    def traverse(self):
        temp = self.head
        while temp:
            print(temp.data, end=" ")
            temp = temp.next
        print()


# ---------------- DRIVER CODE ----------------
dll = DoublyLinkedList()
dll.insert_end(10)
dll.insert_end(20)
dll.insert_end(30)
dll.insert_end(40)

print("Before deletion:")
dll.traverse()

dll.delete_at_pos(3)

print("After deletion:")
dll.traverse()
