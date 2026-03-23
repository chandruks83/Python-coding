import sys
# 1. Reverse a string without using builtin funcion

def str_rev(str_in):
    print(f"str rev is {str_in[::-1]}")

str_rev("moon")


# Fibonacci series
def fibo(n):
    a = 0
    b = 1
    while a < n:
        print(a, end=',')
        a, b = b, a + b

fibo(10)

# Count frequency of characters
def frequency_counter(main_str, sub_str):
    counter = 0
    index = 0
    while(True):
        index = main_str.find(sub_str, index)
        if index > 0 :
            counter+=1
            index+=1
        else:
            break
    print(counter)

frequency_counter("chandrakanth", 'an')

# First non repeating character
def non_repeating_Char(str):
    list_str = list(str)
    non_repeating = ''
    for char in list_str:
        if list_str.count(char) == 1:
            non_repeating = char
            break
    if non_repeating_Char != "":
        print(f"First non repeating character is {non_repeating}")
    else:
        print("There are no non repeating characters")

non_repeating_Char("abcdzabc")

# Largest and second largest in a list
def largest_second_largest(list1):
    largest = []
    l1 = set(list1)
    for j in range(2):
        temp = 0
        for i in l1:
            if i > temp:
                temp = i
        largest.append(temp)
        l1.remove(temp)
    print(f"largest = {largest[0]}\nsecond largest = {largest[1]}")

largest_second_largest([2,1,3,1,4,2,5,2,6,3])

# Check if two strings are anagrams
def check_anagrams(str1, str2):
    if len(str1) == len(str2):
        anagram = True
        l_str1 = list(str1)
        l_str2 = list(str2)
        for i in l_str1:
            if l_str1.count(i) != l_str2.count(i):
                anagram = False
                break
        print(anagram)
    else:
        print("Strings are not of equal lengths")

check_anagrams("secure", "rescue")

# Find common elements in two lists
def common_elements(list1, list2):
    print([x for x in list1 if x in list2])

common_elements([1,2,3,4], [1,3,4])

# Merge two dictionaries
def merge_dicts(d1, d2):
    d1.update(d2)
    print(d1)

merge_dicts({'a':1, 'b':2}, {'c':3, 'd':4})

# Flatten list
def flatten(l):
    f_list = []
    for i in l:
        for j in i:
            f_list.append(j)
    print(f_list)

flatten([[1,1],[5,6,3,4],[3,4,5,6]])

# Number frequency in a list
def number_frequency(l):
    sl = set(l)
    for i in sl:
        print(f"count of {i} is {l.count(i)}")

number_frequency([1,2,2,3,3,3,4,4,4,4])

# *varargs and **kwargs and example
# *args handles variable positional arguments as a tuple, while **kwargs handles variable keyword arguments as a dictionary
def varargs_kwargs(*var, **kwvar):
    print(f"var args is {var}\nkwargs is {kwvar}")

varargs_kwargs(1,2,34, name='cha', code=12)


# Lambda expressions : A lambda function is a one-line anonymous function
def lambda_example(l):
    # Basic lambda expression
    square = lambda x: x*x
    print(f'Basic lambda  = {square(5)}')
    
    # Lambda used inline
    print(f"Lambda used inline = {(lambda x : x * x)(6)}")

    # Lambda with map
    squared_numbers_list = list(map(lambda x: x * x, l))
    print(f"Lambda using maps {squared_numbers_list}")


lambda_example([2,3,4])


# Factorial using recursion
def factorial_recursion(n):
    if n == 0:
        return 1
    return n * factorial_recursion(n-1)
