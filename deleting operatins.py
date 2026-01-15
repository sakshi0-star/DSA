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
        while temp.next:
            temp = temp.next

        temp.next = new_node

    def del_from_beg(self):
        if self.head is None:
            print("list is empty")
            return
        self.head = self.head.next
    def del_from_End(self):
        if self.head is None:
            print("empty")
            return
        if self.head.next is None:
           self.head = None
           return 
        temp = self.head
        while temp.next.next:
            temp = temp.next
        temp.next = None
    
    def del_by_val(self,val):
        temp = self.head 

        while temp and temp.next == val:
            self.head = temp.next
        while temp and temp.next :
            if temp.next.data == val:
                temp.next = temp.next.next
                return
            temp = temp.next
            print(f"{val}not found")
    
    def print_list(self):
        temp = self.head
        while temp:
            print(temp.data,end ="->")
            temp = temp.next
        print("none")      

if __name__ == "__main__":
    ll = LinkedList()

    ll.insert_at_end(10)
    ll.insert_at_end(20)
    ll.insert_at_end(30)

    print("Before deletion:")
    ll.print_list()

    ll.del_by_val(20)

    print("After deletion:")
    ll.print_list()
