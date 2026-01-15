class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def josephus(n, k):
    # Create circular linked list
    head = Node(1)
    prev = head

    for i in range(2, n + 1):
        prev.next = Node(i)
        prev = prev.next

    prev.next = head   # make it circular

    curr = head
    prev = None

    # Eliminate nodes
    while curr.next != curr:
        for _ in range(k - 1):
            prev = curr
            curr = curr.next

        # Remove kth node
        prev.next = curr.next
        curr = curr.next

    return curr.data


# Driver code
N = 7
K = 3
print("Last person alive:", josephus(N, K))
