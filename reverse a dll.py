class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node
        new_node.prev = temp

    def reverse(self):
        curr = self.head
        temp = None

        while curr:
            temp = curr.prev
            curr.prev = curr.next
            curr.next = temp
            curr = curr.prev

        if temp:
            self.head = temp.prev

    def print_list(self):
        temp = self.head
        while temp:
            print(temp.data, end=" ")
            temp = temp.next
        print()


# --drivers code-----"
if __name__ == "__main__":
    dll = DoublyLinkedList()


    values = [1, 2, 3, 4, 5]

    for v in values:
        dll.insert_at_end(v)

    print("Original DLL:")
    dll.print_list()

    dll.reverse()

    print("Reversed DLL:")
    dll.print_list()
