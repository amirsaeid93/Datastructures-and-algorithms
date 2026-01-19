class ListNode():
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next

    def __repr__(self):
        return f'<ListNode: {self.data}>'

class SinglyLinkedList():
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
        return f'<SinglyLinkedList ({self._size} element{plural}): [{values.lstrip(", ")}]>'

    def __len__(self):
        return self._size

    def append(self, value):

        new_node = ListNode(value)


        if self._head is None:
            self._head = self._tail = new_node
        else:
            self._tail.next = new_node
            self._tail = new_node

        # Update list's size
        self._size += 1

    def pop(self):
        if not self._size:
            return None

    # Case: Only one element
        if self._size == 1:
            value = self._head.data
            del self._head
            self._head = self._tail = None
            self._size = 0
            return value

        # Case: Multiple elements
        # Find the SECOND TO LAST node
        current_node = self._head
        while current_node.next != self._tail:  # Stop BEFORE the tail
            current_node = current_node.next

        # Now current_node is the second to last node
        value = self._tail.data
        del self._tail
        current_node.next = None  # CRITICAL: Disconnect the old tail
        self._tail = current_node
        self._size -= 1
        return value
    def insert(self, index, value):

        if index < 0 or index > self._size:
            raise(ValueError('Index out of bounds'))


        previous_node = None
        next_node = self._head

        for _ in range(index):
            previous_node = next_node
            next_node = next_node.next


        new_node = ListNode(value, next_node)


        if previous_node is None:
            self._head = new_node
        else:

            previous_node.next = new_node


        if previous_node == self._tail:
            self._tail = new_node


        self._size += 1

    def remove(self, index):

        if index < 0 or index >= self._size:
            raise ValueError('Index out of bounds')


        if self._size == 0:
            return None


        if index == 0:
            value = self._head.data
            self._head = self._head.next


            if self._size == 1:
                self._tail = None

            self._size -= 1
            return value


        previous_node = self._head
        for _ in range(index - 1):
            previous_node = previous_node.next


        node_to_remove = previous_node.next
        value = node_to_remove.data


        previous_node.next = node_to_remove.next


        if node_to_remove == self._tail:
            self._tail = previous_node

        self._size -= 1
        return value

# Add this to test everything
if __name__ == "__main__":
    ll = SinglyLinkedList()

    # Test append
    ll.append(1)
    ll.append(2)
    ll.append(3)
    print(f"After append: {ll}")

    # Test insert
    ll.insert(1, 99)  # Insert at position 1
    print(f"After insert: {ll}")

    # Test remove
    val = ll.remove(2)  # Remove position 2
    print(f"Removed: {val}")
    print(f"After remove: {ll}")

    # Test pop
    last = ll.pop()  # Remove last
    print(f"Popped: {last}")
    print(f"Final: {ll}")