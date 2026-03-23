def fibo(num):
    fib = []
    a, b = 0, 1
    while (a < num):
        fib.append(a)
        a, b = b, a + b
    return fib

print(fibo(10))
        