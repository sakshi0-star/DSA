class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinkedList:
    def __init__(self):
        self.head = None

    # ✅ Insert at End
    def insert_end(self, data):
        new_node = Node(data)

        # If list is empty
        if self.head is None:
            self.head = new_node
            new_node.next = new_node  # Point to itself
            return

        temp = self.head
        while temp.next != self.head:
            temp = temp.next

        temp.next = new_node
        new_node.next = self.head

    # ✅ Forward Traversal
    def traverse(self):
        if self.head is None:
            print("List is empty")
            return

        print("Circular List:", end=" ")
        temp = self.head
        while True:
            print(temp.data, end=" ")
            temp = temp.next
            if temp == self.head:
                break
        print()

    # ✅ Delete a Node by Value
    def delete_node(self, key):
        if self.head is None:
            print("List is empty")
            return

        curr = self.head
        prev = None

        # Case 1: Only one node
        if curr.data == key and curr.next == self.head:
            self.head = None
            print(f"{key} deleted")
            return

        # Case 2: Deleting head
        if curr.data == key:
            while curr.next != self.head:
                curr = curr.next

            curr.next = self.head.next
            self.head = self.head.next
            print(f"{key} deleted")
            return

        # Case 3: Deleting middle or last
        prev = self.head
        curr = self.head.next

        while curr != self.head:
            if curr.data == key:
                prev.next = curr.next
                print(f"{key} deleted")
                return
            prev = curr
            curr = curr.next

        print("Node not found")
cll = CircularLinkedList()

cll.insert_end(10)
cll.insert_end(20)
cll.insert_end(30)
cll.insert_end(40)

cll.traverse()

cll.delete_node(20)
cll.traverse()

cll.delete_node(10)
cll.traverse()

cll.delete_node(40)
cll.traverse()