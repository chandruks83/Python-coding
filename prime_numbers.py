import math
def is_prime_num(num):
    is_prime = True
    for i in range(2, int(math.sqrt(num))+1):
        if (num % i == 0):
            is_prime = False
            break
    return is_prime
        

def generate_prime(nums):
    return [i for i in range(2, nums) if is_prime_num(i)]


print(generate_prime(100))