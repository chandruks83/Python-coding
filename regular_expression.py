import re

words = "The quick brown 1000 f0x jUmps over the lazy 20000 dog! "

print(re.findall(r'\d+', words)) #it prints only group of numbers

print(re.findall(r'\w+', words)) #it prints alphanumeric characters, excluding special characters and spaces

print(re.findall(r'[a-zA-Z0-9]+',words)) #it prints alphanumeric characters, excluding special characters and spaces

#Using curly braces to specify the number of digits, also using logical or operator (pipe |), this will also print numbers more than
#specified, i.e., it also returns 1234567891011
print(re.findall(r'\+\d{12}|\d{10}|\d{11}', ' 09886734698 9886734698  +919886734698 1234567891011' ))
#output is ['0988673469', '9886734698', '+919886734698', '123456789]

#To limit the number of characters\digits use \b (boundary)
print(re.findall(r'\+\b\d{12}\b|\b\d{10}\b|\b\d{11}\b', ' 09886734698 9886734698  +919886734698 123456789101112' ))
#Output : ['09886734698', '9886734698', '+919886734698']

print(re.findall(r'\b\w{5}\b|\b\w{3}\b', 'The quick brown f0x jUmps over the lazy dog! ' ))
#output: ['The', 'quick', 'brown', 'f0x', 'jUmps', 'the', 'dog']

#[\w.-]+ matches any word, with or without . and -
#@ has no special meaning in regex so need not be escaped, it will be taken literally
print(re.findall(r'[\w.-]+@[\w.-]+\.\w+', 'this is a mail matching test string mail2_pyth@selenium.com, \
only the previous mail id should be returned'))


#Usage of compile
compiled  = re.compile(r'[\w.-]+@[\w.-]+\.\w+')

#search will return the first match
compiled.search('this is a mail matching test string mail1_pyth@selenium.com  \
mail2_pyth@selenium.com, only the previous mail id should be returned').group()

#It will match if the search string is at the beginning
compiled.match('mail1_pyth@selenium.com this is a mail matching test string mail1_pyth@selenium.com \
mail2_pyth@selenium.com, only the previous mail id should be returned')[0]

#Match string starting with capital letters
re.findall(r'[A-Z]\w+', 'Python is Fun. I Love Regex.')

#Extract all hashtags(#python)
re.findall(r'#\w+',"Loving #Python and #coding")

#Find and replace
#remove punctuation
re.sub(r'[^\w\s]', "", 'Hello, world! Welcome.')

#Match pattern dd-mm-yyyy or dd/mm/yyyy
re.findall(r'\d{2}\-\d{2}\-\d{4}|\d{2}\/\d{2}\/\d{4}', "Today's date is 07-07-2025 or 07/07/2025")
