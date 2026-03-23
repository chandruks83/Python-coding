#Returns sum of all digits of a number using recursion

def sum_all(n):
    if n == 0:
        return 0
    return n%10 + sum_all(n//10)

sum_all(1234)
