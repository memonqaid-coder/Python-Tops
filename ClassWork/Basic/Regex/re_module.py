# import re
# st="sun rises in the east"
# r=re.match("sun",st)
# print(r)
# r=re.search("east",st)
# print(r)
# r=re.findall("s",st)
# print(r)
# r=re.finditer("s",st)
# print(next(r))
# r=re.sub("s","S",st)
# print(r)
# r=re.split(" ",st)
# print(r)
# r=re.findall(".s",st)
# print(r)
# r=re.search("^s",st)
# print(r)
# r=re.search("t$",st)
# print(r)
# r=re.findall("su*n",st)
# print(r)
# r=re.findall("su+n",st)
# print(r)
# r=re.findall("su?n",st)
# print(r)
# r=re.findall("[1-9,aeiou]","hello python")
# print(r)
# r=re.search("(l)+","hello python")
# print(r)
# email = input("enter email : ")
# k = re.search(r"^[a-z0-9-_]+@[a-z]+\.[a-z]{2,4}$",email)
# if k is None:
#     print("invalid email")
# else:
#     print(email)

import re

print("\b [password should be of 8 characters and contain 1, uppercase 1, lowercase 1, special char and 1 number]\b")
password = input("enter password : ")

k= re.search(r"^().*[A-Z]?.*\d?.*[@$!%*?&][A-Za-z1-9\d@$!%*?&]{8}$",password)
if k is None:
    print("invalid password")