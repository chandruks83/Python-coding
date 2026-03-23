def frequency_counter(str1):
    counter_dict = {}
    for i in str1:
        if i not in counter_dict:
            index = 0
            cnt = 0
            while(True):
                index = str1.find(i, index)
                if index >= 0:
                    cnt+=1
                    index+=1
                else:
                    break
            counter_dict[i] = cnt
    print(counter_dict)

frequency_counter('chandra')