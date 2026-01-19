def insertion_sort(array):
    """
    Sorts the array using the Insertion sort algorithm.
    """
    for i in range(1, len(array)):
        key = array[i]
        j = i - 1

        # Tässä se siirtää suurempia arvoja oikealle.
        while j >= 0 and array[j] > key:
            array[j + 1] = array[j]
            j -= 1

        # Tässä se asettaa keyn oikealle paikkalle.
        array[j + 1] = key