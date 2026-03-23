def list_tuples_to_dict(lst):
    dict1 = {}
    for k,v in lst:
        dict1[k] = v
    return dict1

print(list_tuples_to_dict([('a',1), ('b',2), ('c',3)]))