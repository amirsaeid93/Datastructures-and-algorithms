class Heap:
    def __init__(self):
        self._heap = []
        self._size = 0

    def _sink(self):
        index = 0

        while True:
            left_child_index = 2 * index + 1
            right_child_index = 2 * index + 2
            smallest = index


            if left_child_index < self._size and self._heap[left_child_index] < self._heap[smallest]:
                smallest = left_child_index


            if right_child_index < self._size and self._heap[right_child_index] < self._heap[smallest]:
                smallest = right_child_index


            if smallest != index:
                self._heap[index], self._heap[smallest] = self._heap[smallest], self._heap[index]
                index = smallest
            else:
                break