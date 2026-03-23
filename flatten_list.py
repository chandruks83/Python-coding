def flatten_list(lst):
    for i in lst:
        if isinstance(i, list):
            yield from flatten_list(i)
        else:
            yield i


print(list(flatten_list([1,2,3,[4,5,6, [7,8,9]]])))
