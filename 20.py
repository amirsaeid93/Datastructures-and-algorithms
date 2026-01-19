class Node:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next

    def __repr__(self):
        return f'<Node: {self.data}>'


class Stack:
    def __init__(self):
        self._top = None
        self._size = 0

    def __len__(self):
        return self._size

    def peek(self):
        return self._top.data if self._top else None

    def push(self, data):
        """
        Add an element to the stack
        """
        new_node = Node(data, self._top)
        self._top = new_node
        self._size += 1

    def pop(self):
        """
        Remove the top node and return its data
        """
        if self._top is None:
            return None

        popped_data = self._top.data
        self._top = self._top.next
        self._size -= 1
        return popped_data

    def __repr__(self):
        elements = []
        current = self._top
        while current:
            elements.append(str(current.data))
            current = current.next

        if self._size == 1:
            return f"<Stack (1 element): [{', '.join(elements)}]>"
        else:
            return f"<Stack ({self._size} elements): [{', '.join(elements)}]>"
