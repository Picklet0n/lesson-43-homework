from tkinter import *
from tkinter import messagebox

window = Tk()
window.title("Password Strength Checker")
window.geometry("500x500")
#status = []
#status_ = 0
characters = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w', 'x','y','z']
numbers = ['0','1','2','3','4','5','6','7','8','9',]
symbols = ['~','`','!','@','#','$','%','^','&','*','(',')','-','=','_','+']
def msg():
    messagebox.showwarning("This page looks dangerous", "Please do not provide any personal data")
foundChar = False
foundLett = False
foundSymb = False

msg()

def check():
    status = ""
    status_ = 0
    password = str(et.get())
    length = len(password)
    if length >= 8:
        status_ += 1
    for keyword in numbers:
        if keyword in password:
            status_ += 1
    for keywords in symbols:
        if keywords in password:
            status_ += 1
    if status_ == 0:
        status = "weak"
    if status_ > 0:
        status = "strong"
    result = Label(window,text=f"Your password strength is {status}")
    result.pack()
    print(status)

lbl = Label(window,text="Enter your password below to check it's strength")
et = Entry(window)
btn = Button(text="check",command=check)
#result = Label(window,text = f"Your password strength is {status}")
lbl.pack()
et.pack()
btn.pack()
window.mainloop()