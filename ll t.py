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

    def insert_at_position(self,position,data):
        new_node = Node(data)

        if position == 0:
            new_node.next = self.head
            self.head = new_node
            return
        temp = self.head

        for i in range (position-1 ):
            if temp is None:
                print("out of range")
                return
            temp = temp.next
        new_node.next = temp.next
        temp.next = new_node

    def traverse(self):
        temp = self.head
        if temp is None:
            print("empty")
            return
        while temp:
           
            print(temp.data , end = "--> ")
            temp = temp.next
        print("none")

    def del_from_beg(self):
        if self.head is None :
            print("ll is empty")
            return
        self.head = self.head.next
    def del_from_end(self):
        if self.head is None:
            print("list is empty")
            return
        if self.head.next is None:
            self.head = None
            return
        temp = self.head
        while temp.next.next :
            temp =temp.next
        temp.next = None
    def delete_by_value(self,value):
        temp =self.head
        if temp and temp.data== value:
            self.head = temp.next
            return
        while temp and temp.next :
            if temp.next.data  == value:
                temp.next = temp.next.next
            return
            temp = temp.next
            print(f"{value} not found")
    def del_at_pos(self,position):
        if self.head is None:
            print("list is empty")
            return
        if position == 0:
            self.head = self.head.next
            return
        temp = self.head
        for i in range(position-1):
            if temp.next is None:
                print("position out of range")
                return
                temp = temp.next

            if temp.next is None:
                print("position of range")
                return
            temp.next = temp.next.next
ll =  LinkedList()
ll.insert_at_end(90)
ll.insert_at_end(22)
ll.traverse()
ll.insert_at_position(2,45)
ll.traverse()
ll.del_from_beg()
print("after deleteing")
ll.traverse()
ll.del_from_end()
print("after del")
ll.traverse()
ll.delete_by_value(22)
ll.traverse()
ll.del_at_pos(0)
print("after deleting")
ll.traverse()


