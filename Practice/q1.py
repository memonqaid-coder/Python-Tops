#count only single words in the string:

# st = "hello python hello java hello python"
# d={}
# for i in st:
#     if d.get(i) is None:
#         d.update({i:1})
#     else:
#         k=d.get(i)
#         k+=1
#         d.update({i:k})
# print(d)
#####################################################
#count only words in the string:
st = "hello python hello java hello python"
d={}
for i in st.split(" "):
    if d.get(i) is None:
        d.update({i:1})
    else:
        k=d.get(i)
        k+=1
        d.update({i:k})
print(d)