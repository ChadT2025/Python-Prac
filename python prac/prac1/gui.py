from tkinter import *

import requests

API_URL = "http://127.0.0.1:5000/api/appointments"


window = Tk()

def show():
    response = requests.get(API_URL)
    data = response.json()

    show_list.delete(0, END)

    for appointment in data['appointments']:
        row_text = (
            f"ID: {appointment[0]}  "
            f"{appointment[1]} {appointment[2]}  "
            f"{appointment[3]}  {appointment[4]}  "
            f"{appointment[5]}"
        )

        show_list.insert(END, row_text)

def add():
    appointment = {
        'name' : name_entry.get(),
        'surname' : surname_entry.get(),
        'description' : description_entry.get(),
        'date' : date_entry.get()
    }

    requests.post(API_URL, json=appointment)
    show()

def update_one_appointment():
    appointment_id = update_entry_id.get()

    requests.put(f"{API_URL}/{appointment_id}", json={'status': 'Complete'})

    show()

def clear():
    show_list.delete(0, END)
    name_entry.delete(0, END)
    surname_entry.delete(0, END)
    description_entry.delete(0, END)
    date_entry.delete(0, END)
    update_entry_id.delete(0, END)

#add

add_lable = Label(window, text='Add an appointment')
add_lable.grid(row=0, column=1, columnspan=2)

name_label = Label(window, text="Name", bg='black', fg='white', width=10)
name_label.grid(row=1, column=0, pady=3, padx=3)

name_entry = Entry(window, width=40)
name_entry.grid(row=1, column=1, pady=3, padx=3)

surname_label = Label(window, text="Surname", bg='black', fg='white', width=10)
surname_label.grid(row=2, column=0, pady=3, padx=3)

surname_entry = Entry(window, width=40)
surname_entry.grid(row=2, column=1, pady=3, padx=3)

description_label = Label(window, text="Description", bg='black', fg='white', width=10)
description_label.grid(row=3, column=0, pady=3, padx=3)

description_entry = Entry(window,  width=40)
description_entry.grid(row=3, column=1, pady=3, padx=3)

date_label = Label(window, text="Date", bg='black', fg='white', width=10)
date_label.grid(row=4, column=0, pady=3, padx=3)

date_entry = Entry(window,  width=40)
date_entry.grid(row=4, column=1, pady=3, padx=3)

add_button = Button(window, text='Add',bg='red', fg='white', pady=2, command=add)
add_button.grid(row=5, column=0,pady=3, padx=3)

#Update
update_lable = Label(window, text='Update Appointment')
update_lable.grid(row=7, column=1, columnspan=2)

update_entry_lable = Label(window, text="Appointment ID", bg='black', fg='white', width=15)
update_entry_lable.grid(row=8, column=0, pady=3, padx=3)


update_entry_id = Entry(window,  width=40)
update_entry_id.grid(row=8,column=1,pady=3, padx=3)

update_button = Button(window, text="Update",bg='red', fg='white', pady=2, command=update_one_appointment)
update_button.grid(row=9,column=0, pady=3, padx=3)

#show
show_lable = Label(window, text="List of Appointments")
show_lable.grid(row=10, column=1, columnspan=2)

show_list = Listbox(window, width=60)
show_list.grid(row=11, column=1, rowspan=10,columnspan=8, pady=5, padx=10)

show_button = Button(window, text='Show List',bg='red', fg='white', pady=2, command=show)
show_button.grid(row=11, column=0)

#clear

clear_button = Button(window, text='Clear List',bg='red', fg='white', pady=2, command=clear)
clear_button.grid(row= 12, column=0)

window.mainloop()



