def frequency_count(in_str):
    set_str = set(in_str)
    return [x for x in set_str if in_str.count(x) == 1]


# without using count
def frequency_count1(in_str):
    return [i for i in in_str if in_str.index(i) == in_str.rindex(i)]


        
        
# print(frequency_count('abbbcccd'))

# print(frequency_count1('abbbcccd'))        