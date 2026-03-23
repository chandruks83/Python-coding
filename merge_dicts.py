def merge_dicts(d1, d2):
    d1.update(d2)
    return d1


d1 = {'a':1, 'b':2}
d2 = {'c':3, 'd':4}

print(merge_dicts(d1, d2))