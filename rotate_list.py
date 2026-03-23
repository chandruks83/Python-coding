def rotate_list(list_to_rotate, steps):
    list_len_steps = len(list_to_rotate) - steps
    return list_to_rotate[list_len_steps:] + list_to_rotate[:list_len_steps]

print(rotate_list([1,2,3,4,5,6,7,8], 3))
