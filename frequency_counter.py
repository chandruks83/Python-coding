def frequency_count(list_of_int):
    return dict([(x, list_of_int.count(x)) for x in set(list_of_int)])

print(frequency_count(['a', 'b', 'c','a', 'b','a']))
