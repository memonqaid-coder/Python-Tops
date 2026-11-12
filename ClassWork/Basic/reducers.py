from functools import reduce
l=[1,2,4,6,7,4,6,5,90,89,57,84,37]
#demo :1
# def sum(x,y):
#     print(x,y)
#     return x+y
# k= reduce(sum,l)
# print (K)

# #demo:2
# def max(x,y):
#    if  x>y:
#         return x
#    else:
#       return y

# k=reduce (max,l)
# print (k)

#type:1
k=reduce(lambda x,y:x * y ,l)
print(list (k))