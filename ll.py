class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    
    def insert_at_end(self,data):
        new_node = Node(data)
        
        if self.head is None:
           self.head = new_node
           return
        
        temp = self.head
        while temp.next :
            temp = temp.next
            temp.next = new_node
    def insert_at_position(self,position,data):
        new_node = Node(data)

    def traverse(self):
        temp = self.head
        
        while temp:
            print(temp.data,end ="-->")
            temp =temp.next
        print("None")

    def delete_from_end(self):
        if self.head is None:
            print("list is empty")
            return
        if self.head.next is None:
            self.head = None
            return
        
        temp = self.head
        while temp.next.next:
            temp = temp.next
            temp.next = None

    def delete_by_val(self, value):
        temp = self.head

        if temp and temp.data == value:
            self.head = temp.next
            return
        while temp and temp.next:
            if temp.next.data == value:
                temp.next = temp.next.next
                return
            temp = temp.next
            print(f"{value} not found")

    def del_at_position(self,position):
        if self.head is None:
            print("list is empty")
            return
        if position ==0:
            self.head = self.head.next
            return
        temp = self.head
        for i in range(position-1):
            if temp.next is None:
                print("position is out of range")
                return
                temp = temp.next

            if temp.next is None:
                print("out")
            return
            temp.next = temp.next.next
                 



ll = LinkedList()
ll.insert_at_end(2)
ll.insert_at_end(9)
print("before insertion")
ll.traverse()
ll.delete_from_end()
print("after insertion")
ll.traverse()


        
        