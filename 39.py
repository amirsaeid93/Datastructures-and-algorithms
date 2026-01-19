def sift_down(array, start, end):

    root = start

    while True:
        left = 2 * root + 1
        right = 2 * root + 2
        largest = root


        if left <= end and array[left] > array[largest]:
            largest = left


        if right <= end and array[right] > array[largest]:
            largest = right


        if largest != root:
            array[root], array[largest] = array[largest], array[root]
            root = largest
        else:
            break
