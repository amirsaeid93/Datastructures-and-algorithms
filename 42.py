def fib(n):
    """
    Calculate the Fibonacci's series value for integer n using Tabulation.
    """

    if n == 0:
        return 1
    if n == 1:
        return 1

    prev2 = 1  # fib(0)
    prev1 = 1  # fib(1)

    for _ in range(2, n + 1):
        curr = prev1 + prev2
        prev2 = prev1
        prev1 = curr

    return prev1
