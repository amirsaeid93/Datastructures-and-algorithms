def check_balance(text):
    stack = Stack()
    opening = "([{"
    closing = ")]}"
    pairs = {')': '(', ']': '[', '}': '{'}

    pair_count = 0

    for i, char in enumerate(text):
        if char in opening:
            stack.push(char)


        elif char in closing:
            top = stack.pop()
            if top is None:
                return f"Match error at position {i}"


            if pairs[char] != top:
                return f"Match error at position {i}"

            pair_count += 1


    if len(stack) > 0:
        return f"Match error at position {len(text) - 1}"


    return f"Ok - {pair_count}"
