from tkinter import*

root = Tk()
root.geometry("555x555")
root.title("My App")

l1= Label(root,text="Username")
l1.grid(row=5,column=5)

l2= Label(root,text="Email")
l2.grid(row=6,column=5)

l3= Label(root,text="Phone")
l3.grid(row=7,column=5)


e1= Entry(root)
e1.grid(row=5,column=7)

e2= Entry(root)
e2.grid(row=6,column=7)

e3= Entry(root)
e3.grid(row=7,column=7)

b=Button(root,text="submit")
b.grid(row=8,column=7)

Q=Button(root,text="quit")
Q.place(x=150,y=100)

root.mainloop()