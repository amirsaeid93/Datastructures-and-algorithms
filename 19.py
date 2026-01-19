class ListNode:
    def __init__(self, data=None, next=None, prev=None):
        self.data = data
        self.next = next
        self.prev = prev

    def __repr__(self):
        return f'<ListNode: {self.data}>'

    def __str__(self):
        return str(self.data)


class DoublyLinkedList:
    def __init__(self):
        self._head = self._tail = None
        self._size = 0

    def __repr__(self):
        current_node = self._head
        values = ''
        while current_node:
            values += f', {current_node.data}'
            current_node = current_node.next
        plural = '' if self._size == 1 else 's'
        return f'<DoublyLinkedList ({self._size} element{plural}): [{values.lstrip(", ")}]>'

    def __len__(self):
        return self._size

    def __iter__(self):
        self._iter_index = self._head
        return self

    def __next__(self):
        if self._iter_index:
            value = self._iter_index.data
            self._iter_index = self._iter_index.next
            return value
        else:
            raise StopIteration

    def __getitem__(self, index):

        if index < 0 or index >= self._size:
            raise(ValueError('Index out of bounds'))


        current_node = self._head
        for _ in range(index):
            current_node = current_node.next


        return current_node.data

    def __setitem__(self, index, value):

        if index < 0 or index >= self._size:
            raise(ValueError('Index out of bounds'))


        current_node = self._head
        for _ in range(index):
            current_node = current_node.next


        current_node.data = value

    def append(self, value):

        new_node = ListNode(value, next=None, prev=self._tail)


        if self._head is None:
            self._head = self._tail = new_node
        else:

            self._tail.next = new_node
            self._tail = new_node


        self._size += 1

    def pop(self):

        if not self._size:
            return None


        node_to_remove = self._tail
        previous_node = node_to_remove.prev


        if node_to_remove == self._tail:
            self._head = None
        else:

            previous_node.next = None   # It is now the last node


        self._tail = previous_node


        self._size -= 1
        value = node_to_remove.data
        del(node_to_remove)
        return value

    def insert(self, index, value):

        if index < 0 or index > self._size:
            raise(ValueError('Index out of bounds'))


        previous_node = None
        next_node = self._head

        for _ in range(index):
            previous_node = next_node
            next_node = next_node.next


        new_node = ListNode(value, prev=previous_node, next=next_node)


        if previous_node is None:
            self._head = new_node
        else:

            previous_node.next = new_node


        if next_node is None:
            self._tail = new_node
        else:

            next_node.prev = new_node


        self._size += 1

    def remove_by_value(self, value):

        current_node = self._head
        index = 0
        while current_node and current_node.data != value:
            current_node = current_node.next
            index += 1


        if not current_node:
            return None

        previous_node = current_node.prev
        next_node = current_node.next


        if previous_node is None:
            self._head = next_node
        else:
            # If not, update previous node
            previous_node.next = next_node


        if next_node is None:
            self._tail = previous_node
        else:

            next_node.prev = previous_node


        self._size -= 1
        del(current_node)
        return index

    def contains(self, value):

        for node_value in self:
            if value == node_value:
                return True
        return False

    def clear(self):

        current_node = self._head
        while current_node:
            next = current_node.next
            del(current_node)
            current_node = next


        self._head = self._tail = None
        self._size = 0

    def remove(self, index):

        if self._size == 0:
            raise ValueError("Index out of bounds")


        if index < 0 or index >= self._size:
            raise ValueError("Index out of bounds")


        current_node = self._head
        for _ in range(index):
            current_node = current_node.next

        value = current_node.data
        prev_node = current_node.prev
        next_node = current_node.next


        if prev_node is None:
            self._head = next_node
            if next_node:
                next_node.prev = None
            else:

                self._tail = None


        elif next_node is None:
            self._tail = prev_node
            prev_node.next = None


        else:
            prev_node.next = next_node
            next_node.prev = prev_node

        self._size -= 1
        del current_node
        return value
