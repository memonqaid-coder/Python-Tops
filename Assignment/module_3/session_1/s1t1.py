l = [
    "\nA-101|","Rohan Desai|","Aug|","1800",
    "\nA-101|","Rohan Desai|","Aug|","1800"
]
f = open("payments.txt",'a')
f.writelines(l)
f.close()