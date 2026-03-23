import json
dict_data = {'apple':1, 'pomegrenate':2}
serialized_data = json.dumps(dict_data)
print(f'serialized_data and type = {type(serialized_data)}, {serialized_data}')

deserialized_data = json.loads(serialized_data)
print(f'deserialized_data and type = {type(deserialized_data)}, {deserialized_data}')

with open('Test.txt', 'w+') as tx:
    json.dump(dict_data, tx)


with open('Test.txt') as tx1:
    print(json.load(tx1))
