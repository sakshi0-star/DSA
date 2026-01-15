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

    def traverse(self):
        temp = self.head
        if temp is None:
            print("empty")
        while temp:
            print(temp.data , end = " ")
            temp = temp.next
        print("none")

    def search( self,target):
        temp = self.head
        while temp:
         if temp.data == target:
            print(f" {target} exists")
         else :
            temp = temp.next
ll =LinkedList()
ll.insert_at_end(12)
ll.insert_at_end(90)
ll.insert_at_end(1526)
ll.insert_at_end(222)
ll.traverse()
target = 90
sea = ll.search(target)
print(sea)

        


