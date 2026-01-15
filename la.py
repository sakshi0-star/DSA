class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    def max_min(self):
      if self.head is None:
        print("List is empty")
        return

      temp = self.head
      minimum = temp.data
      maximum = temp.data

      while temp:
         if temp.data > maximum:
            maximum = temp.data
         if temp.data < minimum:
            minimum = temp.data
         temp = temp.next

      print("Max:", maximum)
      print("Min:", minimum)
ll = LinkedList()
ll.insert_at_end(12)
ll.insert_at_end(90)
ll.insert_at_end(1526)
ll.insert_at_end(222)
ll.max_min()