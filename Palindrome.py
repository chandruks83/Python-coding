str1 = 'mom'
str_rev=''
for i in range(len(str1) - 1, -1, -1):
    str_rev=str_rev+str1[i]
if str_rev == str1:
    print("palindrome")
else:
    print("not palindrome")
