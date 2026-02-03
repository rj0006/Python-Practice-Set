class Node:
    def __init__(self, item = None, next = None):
        self.item = item
        self.next = next

class SinglyList:
    def __init__(self, start = None):
        self.start = start
    def AddElement(self, data):
        n = Node(data, self.start)
        self.start = n
        
    def printStatement(self):
        temp = self.start
        while temp is not None:
            print(temp.item, end=', ')
            temp = temp.next
        
obj = SinglyList()
obj.AddElement(34)
obj.AddElement(354)
obj.AddElement(45)
obj.AddElement(65)
obj.printStatement()

obj1.insertAtLast(34)