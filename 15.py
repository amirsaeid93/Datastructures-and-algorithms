class ListNode:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next

    def __repr__(self):
        return f'<ListNode: {self.data}>'


class SinglyLinkedList:
    def __init__(self):
        self._head = None

    def __repr__(self):
        current_node = self._head
        values = ''
        while current_node:
            values += f', {current_node.data}'
            current_node = current_node.next
        return f'<SinglyLinkedList: [{values.lstrip(", ")}]>'

    def append(self, value):
        """Append a value to the end of the list"""
        node = ListNode(value)
        if not self._head:
            self._head = node
        else:
            current_node = self._head
            while current_node.next is not None:
                current_node = current_node.next
            current_node.next = node

    def pop(self):
        """Remove the last element and return its data"""
        # Case 1: Empty list
        if self._head is None:
            return None

        # Case 2: Only one node
        if self._head.next is None:
            value = self._head.data
            del self._head
            self._head = None
            return value

        # Case 3: More than one node
        current_node = self._head
        while current_node.next.next is not None:  # stop at 2nd to last
            current_node = current_node.next

        value = current_node.next.data
        del current_node.next  # remove last node
        current_node.next = None
        return value

    # Test the linked list
if __name__ == "__main__":
    # Create a new linked list
    my_list = SinglyLinkedList()

    # Append some values
    my_list.append(10)
    my_list.append(20)
    my_list.append(30)

    # Print the list
    print("Initial list:", my_list)

    # Pop a value
    popped_value = my_list.pop()
    print(f"Popped value: {popped_value}")
    print("List after pop:", my_list)

    # Pop another value
    popped_value = my_list.pop()
    print(f"Popped value: {popped_value}")
    print("List after pop:", my_list)
