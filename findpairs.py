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

    def forward_traversal(self):
        temp = self.head
        print("Forward Traversal:", end=" ")
        while temp:
            print(temp.data, end=" ")
            temp = temp.next
        print()
    def find_pairs(self,k):
       left = self.head
       right = self.head

       while right.next:
            right = right.next

       found = False

       while left != right and left.prev != right:
            curr_sum = left.data + right.data

            if curr_sum == k:
                print(f"{left.data , right.data}", end = " ")
                found = True
                left =left.next
                right = right.prev
            
            elif curr_sum < k:
                left = left.next

            else:
                right = right.prev

            if not found:
             print("No pairs found")
            else:
             print()


dll = DoublyLinkedList()
dll.insert_end(1)
dll.insert_end(2)
dll.insert_end(3)


print("forwaard traversal")
dll.forward_traversal()

dll.find_pairs(3)