def interpolation_search(array, value, left=0, right=None):
    """
    Performs an Interpolation search in the array for the given value.
    """

    if right is None:
        right = len(array) - 1

    # Jos array on tyhjä
    if len(array) == 0:
        return None

    # Iteroidaan kunnes hakurajat ovat validit
    while left <= right and array[left] <= value <= array[right]:

        # Vältetään jako nollalla, jos array[left] == array[right]
        if array[left] == array[right]:
            if array[left] == value:
                return left
            else:
                return None

        # Lasketaan interpolointi-piste
        pos = left + ( (value - array[left]) * (right - left) ) // (array[right] - array[left])

        # Jos laskettu pos menee yli rajojen → palautetaan None
        if pos < left or pos > right:
            return None

        # Arvo löytyi
        if array[pos] == value:
            return pos

        # Haetaan oikea puolisko
        elif array[pos] < value:
            left = pos + 1
        else:
            right = pos - 1

    return None