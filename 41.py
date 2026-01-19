def merge_sort(array):
    """
    Sort the array using the Merge sort algorithm.
    Returns a NEW sorted array without modifying the original.
    """


    if len(array) <= 1:
        return array[:]

    mid = len(array) // 2


    left = merge_sort(array[:mid])
    right = merge_sort(array[mid:])


    return merge(left, right)


def merge(left, right):
    """In this method it merges two sorted arrays from the previous method
        into one sorted array."""
    result = []
    i = j = 0


    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1


    result.extend(left[i:])
    result.extend(right[j:])

    return result
