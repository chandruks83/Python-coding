def count_characters(str1):
    set_str = set(str1)
    return [x+str(str1.count(x)) for x in set_str]
    

ch = count_characters('aabbbccccd')
print(ch)
    
