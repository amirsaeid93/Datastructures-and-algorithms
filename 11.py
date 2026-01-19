def combine_lists(list1, list2):
    combined = []
    i, j = 0, 0

    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            combined.append(list1[i])
            i += 1
        else:
            combined.append(list2[j])
            j += 1

    combined.extend(list1[i:])
    combined.extend(list2[j:])

    return combined

result1 = combine_lists([1, 3, 5], [2, 4, 6])
print("Result 1:", result1)  # Output: [1, 2, 3, 4, 5, 6]

result2 = combine_lists([1, 2, 7, 9], [3, 4, 8])
print("Result 2:", result2)  # Output: [1, 2, 3, 4, 7, 8, 9]

result3 = combine_lists([10, 20, 30], [5, 15, 25, 35])
print("Result 3:", result3)

result4 = list(reversed(result3))
print("Result 4:", result4)