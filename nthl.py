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

    def nth_from_end(self, n):
        slow = self.head
        Fast = self.head

        # Move slow pointer n steps ahead
        for _ in range(n):
            if slow is None:
                print("n is greater than length of list")
                return
            slow = slow.next

        # Move both pointers
        while slow:
            slow = slow.next
            Fast = Fast.next

        print(f"{n}th node from end is:", Fast.data)
if __name__ == "__main__":
    ll = LinkedList()

    ll.insert_at_end(10)
    ll.insert_at_end(20)
    ll.insert_at_end(30)
    ll.insert_at_end(40)
    ll.insert_at_end(50)

    ll.nth_from_end(3)
