def get_pairs(numbers):
    even_q = Queue()
    odd_q = Queue()
    result = []

    for n in numbers:
        if n % 2 == 0:
            odd_val = odd_q.dequeue()
            if odd_val is not None:
                result.append((n, odd_val))
            else:
                even_q.enqueue(n)
        else:
            even_val = even_q.dequeue()
            if even_val is not None:
                result.append((even_val, n))
            else:
                odd_q.enqueue(n)

    return result
