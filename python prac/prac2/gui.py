from tkinter import *

import requests

API_URL = 'http://127.0.0.1:5000/api/students'

window = Tk()

#show

def show():
    response = requests.get(API_URL)
    data = response.json()

    show_list.delete(0,END)

    for student in data['students']:
        row_text = (
            f"ID: {student[1]}  "
            f"{student[2]} {student[3]}  "
            f"{student[4]}%"
        )

        show_list.insert(END, row_text)


show_lable = Label(window, text='Students')
show_lable.grid(row=0,column=0,columnspan=2)

show_list = Listbox(window)
show_list.grid(row=1,column=3, rowspan=15, columnspan=10)

show_button = Button(window, text='Show', pady=3, command=show)
show_button.grid(row=2,column=0,pady=3,padx=3)

#add

def add():
    student_data = {
        'name': name_entry.get(),
        'surname': surname_entry.get(),
        'mark': int(mark_entry.get())
    }

    requests.post(API_URL, json=student_data)

    show()

enrty_lable = Label(window,text="Please Enter Student Details")
enrty_lable.grid(row=3,column=0, columnspan=2)

name_lable = Label(window, text='Name')
name_lable.grid(row=4, column=0)

name_entry = Entry(window)
name_entry.grid(row=4, column=1)

surname_lable = Label(window, text='Surname')
surname_lable.grid(row=5, column=0)

surname_entry = Entry(window)
surname_entry.grid(row=5, column=1)

mark_lable = Label(window, text='Mark')
mark_lable.grid(row=6, column=0)

mark_entry = Entry(window)
mark_entry.grid(row=6, column=1)

add_button = Button(window, text='Add', pady=3, command=add)
add_button.grid(row=7,column=0,pady=3,padx=3)

#update

def update():
    student_id = update_id_entry.get()

    new_mark = int(update_mark_entry.get())

    requests.put(f"{API_URL}/{student_id}", json={'mark': int(new_mark)})

    show()

update_enrty_lable= Label(window, text="Update Student Mark")
update_enrty_lable.grid(row=8,column=0, columnspan=2)

update_lable = Label(window, text='Student ID')
update_lable.grid(row=9,column=0)

update_id_entry = Entry(window)
update_id_entry.grid(row=9, column=1)

update_mark_lable = Label(window, text='Mark')
update_mark_lable.grid(row=10,column=0)

update_mark_entry = Entry(window)
update_mark_entry.grid(row=10, column=1)

update_button = Button(window, text='Update', pady=3, command=update)
update_button.grid(row=11,column=0,pady=3,padx=3)


window.mainloop()