class Node:
    def __init__(self, data):
        self.data = data
        self.ref = None

class LinkedList:
    def __init__(self):
        self.head = None

    def add_node(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.ref:
                current = current.ref
            current.ref = new_node

    def printList(self, node):
        while node is not None:
            print(f"{node.data}", end="")
            if node.ref is not None:
                print(" -> ", end="")
            node = node.ref
        print()        

    def reversed_linkedlist(self):
        if self.head is None:
            return
        current = self.head
        previous = None
        while current is not None:
            next_node = current.ref 
            current.ref = previous
            previous = current
            current = next_node  
        return previous


li = LinkedList()
li.add_node(1)
li.add_node(2)
li.add_node(3)
li.add_node(4)
# li.print_linkedlist()
head = li.reversed_linkedlist()
li.printList(head)
