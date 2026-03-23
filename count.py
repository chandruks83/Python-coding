def counter(str_to_count):
    str_list = list(str_to_count)
    set_str =  set(str_to_count)
    dict_count = {}
    for i in set_str:
        dict_count[i] = str_list.count(i)
    print(dict_count)


counter('transunion')

