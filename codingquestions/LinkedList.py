class Node:
    def __init__(self, data):
        self.data = data
        self.ref = None

class LinkedList:
    def __init__(self):
        self.head = None

    def print_linkedlist(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.ref
        print("None")

    def add_node(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.ref:
                current = current.ref
            current.ref = new_node


li = LinkedList()
li.add_node(1)
li.add_node(2)
li.add_node(3)
li.print_linkedlist()
li.add_node(4)
li.print_linkedlist()
li.add_node(5)
li.print_linkedlist()