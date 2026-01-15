# 1️⃣ Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# 2️⃣ LinkedList class
class LinkedList:
    def __init__(self):
        self.head = None
def insert_at_position(self, data, pos):
    new_node = Node(data)

    # Case 1: Insert at beginning
    if pos == 1:
        new_node.next = self.head
        self.head = new_node
        return

    temp = self.head
    count = 1

    # Move to (pos - 1)th node
    while temp and count < pos - 1:
        temp = temp.next
        count += 1

    if temp is None:
        print("Position out of range")
        return

    # Insert node
    new_node.next = temp.next
    temp.next = new_node
