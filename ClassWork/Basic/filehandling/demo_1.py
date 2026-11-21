f=open("test.txt",'w')
f.write("Hello, this is a test file.\n")
f.close()

l=["This is line 1.\n", "This is line 2.\n", "This is line 3.\n",
   "Python is a popular programming language.\n"]
f=open("test.txt",'a')
f.writelines(l)
f.close()

f=open("test.txt",'r')
data=f.read()
print(data)
f.close()

f=open("test.txt",'r')
data=f.readlines()
print(data)
f.close()

f=open("test.txt",'r')
data=f.readline()
print(data)
f.close()


f=open("test.txt",'r')
while True:
    data=f.readline()
    if not data:
        break
    print(data)
f.close()

search = input("Enter a letter or word to search for: ").strip()
if not search:
    print("Please enter a letter or word.")
else:
    found = False
    with open("test.txt", "r") as f:
        for sentence in f:
            if search.casefold() in sentence.casefold():
                print(sentence, end="")
                found = True

    if not found:
        print("No matching sentence found.")
