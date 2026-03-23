import re

def process_file(file):
    with open(file, "r") as f:
       content = re.sub(r'[^\w\s]', '', f.read())
       content=content.replace('\n', " ")
       list_of_content = content.split(" ")
       return [(x, list_of_content.count(x)) for x in set(list_of_content)]


print(process_file("/Users/shilpachandrakanth/Python_Selenium/readme.txt"))
