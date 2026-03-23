def is_anagram(str1, str2):
    anagram = True
    if len(str1) == len(str2):
        l1 = list(str1)
        l2 = list(str2)
        s1 = set(l1)
        for i in s1:
            if l1.count(i) != l2.count(i):
                anagram = False
                exit
    else:
        anagram = False
    return anagram

print(is_anagram('gods', 'dogg'))


try:
    pass

except:
    pass

finally:
    pass
