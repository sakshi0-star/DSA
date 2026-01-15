# 1️⃣ Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# 2️⃣ LinkedList class
class LinkedList:
    def __init__(self):
        self.head = None

    
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node
    
    def insert_at_specificPosition(self,data,position):
        new_node = Node(data)

        #insert at position 
        if position == 0:
            new_node.next =self.head
            self.head = new_node
            return
        temp = self.head
        count = 0
        while temp and count<position-1:
            temp = temp.next
            count +=1
        if temp is None:
            print("ll is empty")
            return
        new_node.next = temp.next
        temp.next = new_node


    def print_list(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")
ll = LinkedList()
ll.insert_at_beginning(90)
ll.insert_at_end(455)
ll.insert_at_specificPosition(89,1)
p = ll.print_list()
print(p)

