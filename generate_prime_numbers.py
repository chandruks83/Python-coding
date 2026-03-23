def is_prime(n):
    is_prime = True
    if n == 1 or n == 2:
        exit
    for i in range(2, n//2):
        if n % i == 0:
            is_prime = False
            exit
    return is_prime

def generate_prime(n):
    prime_list = [i for i in range(3, n, 2) if is_prime(i)]
    prime_list.insert(0, 2)
    return prime_list

print(generate_prime(50))
