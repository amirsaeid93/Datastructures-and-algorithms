def custom_encoder(text):
    reference_string = 'abcdefghijklmnopqrstuvwxyz'
    positions = []

    for char in text:
        index = reference_string.find(char.lower())
        positions.append(index if index != -1 else -1)
    return positions

result = custom_encoder(str(input("Please enter any string:")))
print(result)  # Output: [7, 4, 11, 11, 14]