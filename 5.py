s = str(input("Please enter any string:"))

vowels = 'aeiouAEIOU'

count = sum(1 for char in s if char in vowels)

print(f"Number of vowels: {count}")