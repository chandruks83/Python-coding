#Generate first n fibonacci numbers

def fibonacci(n):
    a, b = 0, 1
    fib = [a]
    for _ in range(n-1):
        a, b = b, a + b
        fib.append(a)
    return fib

print(fibonacci(10))
