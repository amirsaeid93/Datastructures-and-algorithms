def heap_sort(array):
    """
    Sorting the array by using the Heapsort algorithm.
    """

    n = len(array)


    for i in range(n // 2 - 1, -1, -1):
        sift_down(array, i, n - 1)


    for end in range(n - 1, 0, -1):
        array[0], array[end] = array[end], array[0]


        sift_down(array, 0, end - 1)
