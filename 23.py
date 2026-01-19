class Queue:
    def __init__(self):
        self._head = None
        self._tail = None
        self._size = 0

    def enqueue(self, data):
        new_node = ListNode(data)

        if self._tail is None:
            self._head = new_node
            self._tail = new_node
        else:
            new_node.next = self._tail
            self._tail = new_node

        self._size += 1

    def dequeue(self):
        if self._head is None:
            return None


        if self._head == self._tail:
            value = self._head.data
            self._head = None
            self._tail = None
            self._size = 0
            return value


        current = self._tail
        while current.next != self._head:
            current = current.next

        value = self._head.data
        self._head = current
        self._head.next = None
        self._size -= 1
        return value

    def __repr__(self):
        values = []
        current = self._tail
        while current:
            values.append(str(current.data))
            current = current.next

        plural = '' if self._size == 1 else 's'
        return f'<Queue ({self._size} element{plural}): [{", ".join(values)}]>'
