class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.previous = None


class Queue:
    def __init__(self):
        self.left = None
        self.right = None

    def push_left(self, data):
        new_node = Node(data)

        if self.left is None:
            self.left = new_node
            self.right = new_node
        else:
            new_node.next = self.left
            self.left.previous = new_node
            self.left = new_node

    def push_right(self, data):
        new_node = Node(data)

        if self.right is None:
            self.left = new_node
            self.right = new_node
        else:
            new_node.previous = self.right
            self.right.next = new_node
            self.right = new_node

    def pop_left(self):
        if self.left is None:
            return None

        data = self.left.data

        if self.left == self.right:
            self.left = None
            self.right = None
        else:
            self.left = self.left.next
            self.left.previous = None

        return data

    def pop_right(self):
        if self.right is None:
            return None

        data = self.right.data

        if self.left == self.right:
            self.left = None
            self.right = None
        else:
            self.right = self.right.previous
            self.right.next = None

        return data

    def print_queue(self):
        current = self.left

        while current is not None:
            print(current.data)
            current = current.next


queue = Queue()

queue.push_left(20)
queue.push_left(10)
queue.push_right(30)
queue.push_right(40)

queue.print_queue()

print("Removed left:", queue.pop_left())
print("Removed right:", queue.pop_right())

queue.print_queue()
