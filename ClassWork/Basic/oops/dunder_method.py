# class demo:
#     i=15
#     def __init__(self):
#         print("This is constructor")
#     def __str__(self):
#         return "This is str method"
# d=demo()
# print(d)


# class sample:
#     def __init__(self,a,b):
#         self.a=a
#         self.b=b
#     def __eq__(self, value):
#         return self.a==value.a and self.b==value.b
# s=sample(2,3)
# s1=sample(2,3)
# print(s==s1)


class run:
    def __init__(self,a):
        self.a=a
    def __len__(self):
        return len(self.a)
    def __getitem__(self,key):
        return self.a[key]
    def __setitem__(self,key,value):
        self.a[key]=value
    def __str__(self):
        return str(self.a)
r=run([1,2,3,4,5])
print(len(r))
print(r[0])
r[0]=10
print(r)