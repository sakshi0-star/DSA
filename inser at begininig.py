class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


def insert_at_front(head, data):
    new_node = Node(data)

    # If list is empty
    if head is None:
        return new_node

    new_node.next = head
    head.prev = new_node
    return new_node


def print_list(head):
    temp = head
    while temp:
        print(temp.data, end=" <-> ")
        temp = temp.next
    print("NULL")


# Driver Code
head = Node(2)
head.next = Node(3)
head.next.prev = head
head.next.next = Node(4)
head.next.next.prev = head.next

print("Original DLL:")
print_list(head)

data = 1
head = insert_at_front(head, data)

print("After inserting at beginning:")
print_list(head)
