class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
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

    def remove_duplicates_no_space(self):
        current= self.head

        while current:
            runner = current
            while runner.next:
                if runner.next.data == current.data:
                    runner.next = runner.next.next
                else:
                    runner = runner.next
            current = current.next

    def print_list(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")


# 🔹 DRIVER CODE
if __name__ == "__main__":
    ll = LinkedList()

    ll.insert_at_end(222)
    ll.insert_at_end(2929)
    ll.insert_at_end(222)
    ll.insert_at_end(100)
    ll.insert_at_end(2929)

    print("Before removing duplicates:")
    ll.print_list()

    ll.remove_duplicates_no_space()

    print("After removing duplicates:")
    ll.print_list()
