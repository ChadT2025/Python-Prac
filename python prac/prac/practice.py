# from tkinter import *

# window = Tk()

# count = 0

# photo = PhotoImage(file='scissors-emoji.png')

# def click():
#     global count
#     count += 1
#     lable.config(text=count)

# button = Button(window, text="Click me !!!")

# button.config(command=click,
#               font=('Ink Free', 50, 'bold'),
#               bg="red",
#               fg="black",
#               activebackground="red",
#               activeforeground="black",
#               image=photo,
#               compound='bottom')

# button.pack()

# lable = Label(window, text=count)
# lable.config(font=('Monospace', 50,),
#              compound='top')
# lable.pack()

# window.mainloop()


# from tkinter import *

# window = Tk()

# photo = PhotoImage(file='scissors-emoji.png')

# label = Label(window,
#               text='Hello World',
#               font=('Arial', 40, 'bold'),
#               fg='#00FF00',
#               bg='black',
#               relief=RAISED,
#               bd=10,
#               padx=20,
#               pady=20,
#               image=photo,
#               compound='bottom')
# label.pack()

# window.mainloop()

# from tkinter import *

# window = Tk()

# def submit():
#     username = entry.get()
#     print(f"Hello, {username}")

# def delete():
#     entry.delete(0,END)


# entry = Entry()

# entry.config(font=('Arial', 50, 'bold'),
#              fg='#00FF00',
#              bg='black',
#              show='*',
#              width=10)

# #entry.insert(0,'Spongebob')

# entry.pack()

# submit = Button(window, text='Submit', command=submit)
# submit.pack(side = RIGHT)

# delete = Button(window, text='Delete', command=delete)
# delete.pack(side = RIGHT)

# baskspace = Button(window, text='Back Space')

# window.mainloop()

# from tkinter import *

# window = Tk()

# def submit():
#     food= []
#     for index in listbox.curselection():
#         food.insert(index, listbox.get(index))

#     print('you have orderd')

#     for index  in food:
#         print(index)

# def add():
#     listbox.insert(listbox.size(), entrybox.get())

# def delete():
#     for index in reversed(listbox.curselection()):
#         listbox.delete(index)

# listbox = Listbox(window,
#                   bg='white',
#                   font=('Arial',35),
#                   width=12,
#                   selectmode=MULTIPLE)

# listbox.config(height=listbox.size())

# listbox.pack()

# listbox.insert(1,'pizza')
# listbox.insert(2,'sandwitch')
# listbox.insert(3,'burger')
# listbox.insert(4,'borito')
# listbox.insert(5,'sushi')

# entrybox = Entry(window)
# entrybox.pack()

# submit = Button(window, text='submit', command=submit)
# submit.pack()

# add = Button(window, text='add', command=add)
# add.pack()

# delete = Button(window, text='delete', command=delete)
# delete.pack()




# window.mainloop()

from tkinter import *

window = Tk()

title = Label(window, text='Enter In Your Inf0', font=('Arial',25)).grid(row=0,column=0,columnspan=2)

firstNamelabel = Label(window, text="First Name").grid(row=1,column=0)
firstnameentry = Entry(window).grid(row=1, column=1)

lastNamelabel = Label(window, text="Last Name").grid(row=2,column=0)
lastnameentry = Entry(window).grid(row=2, column=1)

emaillabel = Label(window, text="Email").grid(row=3,column=0)
emailentry = Entry(window).grid(row=3, column=1)

submit = Button(window, text='Submit').grid(row=4, column=0, columnspan=2)

window.mainloop()