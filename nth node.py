class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# 2️⃣ LinkedList class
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

    def traverse(self):
        temp = self.head
        if temp is None:
            print("empty")
        while temp:
            print(temp.data , end = " ")
            temp = temp.next
        print("none")
    def remove_duplicates(self):
        temp = self.head
        while temp:
            if temp not in temp.data:
                return temp
ll = LinkedList()
ll.insert_at_end(222)
ll.insert_at_end(2929)
ll.insert_at_end(2929)
rd = ll.remove_duplicates()
print(rd)
        

        


