# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Solution:
    def reverse_List(self, head):
        prev = None
        curr = head

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        return prev


def print_list(head):
    temp = head
    while temp:
        print(temp.data, end=" -> ")
        temp = temp.next
    print("NULL")


if __name__ == "__main__":
    # Create linked list: 1 -> 2 -> 3 -> 4
    head = Node(1)
    head.next = Node(2)
    head.next.next = Node(3)
    head.next.next.next = Node(4)

    print("Original list:")
    print_list(head)

    sol = Solution()
    head = sol.reverse_List(head)

    print("Reversed list:")
    print_list(head)
