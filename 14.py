class ReservedMemory:
    def __init__(self, size):
        self.data = [0] * size

    def __getitem__(self, index):
        return self.data[index]

    def __setitem__(self, index, value):
        self.data[index] = value

    def copy(self, target, source_start=0, target_start=0, length=0):
        for i in range(length):
            target.data[target_start + i] = self.data[source_start + i]


class IntArray:
    def __init__(self):
        self.element_size = 1
        self.length = 0
        self.memory = ReservedMemory(0)

    def _read_value(self, index):
        return self.memory[index]

    def _write_value(self, memory, index, value):
        memory[index] = value

    def append(self, value):
        self.insert(self.length, value)

    def insert(self, index, value):
        new_mem = ReservedMemory(self.length + 1)

        # copy left part
        for i in range(index):
            new_mem[i] = self.memory[i]

        # insert new value
        new_mem[index] = value

        # copy right part
        for i in range(index, self.length):
            new_mem[i + 1] = self.memory[i]

        self.memory = new_mem
        self.length += 1

    def pop(self):
        """Removes the last element and returns it."""
        if self.length == 0:
            raise IndexError("pop from empty IntArray")

        value = self.memory[self.length - 1]
        new_mem = ReservedMemory(self.length - 1)

        # copy all except the last element
        for i in range(self.length - 1):
            new_mem[i] = self.memory[i]

        self.memory = new_mem
        self.length -= 1
        return value

    def __getitem__(self, index):
        return self._read_value(index)

    def search(self, value: int) -> int:
        for i in range(self.length):
            if self.__getitem__(i) == value:
                return i
        return -1


# THEN ADD USAGE CODE:
if __name__ == "__main__":
    # Create an IntArray
    arr = IntArray()

    # Add some elements
    arr.append(10)
    arr.append(20)
    arr.append(30)

    # Insert an element
    arr.insert(1, 15)

    # Print the array contents
    print("Array contents:")
    for i in range(arr.length):
        print(f"arr[{i}] = {arr[i]}")

    # Search for an element
    index = arr.search(15)
    print(f"\nSearch for 15: Found at index {index}")

    # Pop an element
    popped = arr.pop()
    print(f"\nPopped element: {popped}")

    print("\nArray after pop:")
    for i in range(arr.length):
        print(f"arr[{i}] = {arr[i]}")