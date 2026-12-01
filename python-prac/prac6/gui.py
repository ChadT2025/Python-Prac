from tkinter import *

import requests

API_URL = "http://127.0.0.1:5000/api/bookings"

window = Tk()

def show():
    response = requests.get(API_URL)
    data = response.json()

    show_list.delete(0, END)

    for booking in data['bookings']:
        row_text = (
            f"ID: {booking[1]} |  "
            f"{booking[2]} {booking[3]}  "
            f"{booking[4]}  {booking[5]}  "
            f"{booking[6]}  {booking[7]}"
        )

        show_list.insert(END, row_text)

def add():
    booking_data = {
        'name': name_entry.get(),
        'surname': surname_entry.get(),
        'registration' : regisration_entry.get(),
        'type': type_entry.get(),
        'date': date_entry.get()
    }

    requests.post(API_URL, json=booking_data) 

    show()

def update():
    booking_id = update_entry.get()

    requests.put(f"{API_URL}/{booking_id}", json={'status': 'Complete'})

    show()

def delete():
    booking_id = delete_entry.get()

    requests.delete(f"{API_URL}/{booking_id}")

    show()

def showone():
    booking_id = show1_entry.get()

    response = requests.get(f"{API_URL}/{booking_id}")
    
    data = response.json()

    show_list.delete(0, END)

    for booking in data['bookings']:
            row_text = (          
            f"ID: {booking[1]} |  "
            f"{booking[2]} {booking[3]}  "
            f"{booking[4]}  {booking[5]}  "
            f"{booking[6]}  {booking[7]}"
            )
            
            show_list.insert(END, row_text)

    


add_label = Label(window, text='Add one booking', width=20)
add_label.grid(row=0, column=0)

name_lable = Label(window, text='Name', width=20)
name_lable.grid(row=1, column=0, pady=3, padx=3)

name_entry = Entry(window)
name_entry.grid(row=1, column=1, pady=3, padx=3)

surname_lable = Label(window, text='Surname', width=20)
surname_lable.grid(row=2, column=0, pady=3, padx=3)

surname_entry = Entry(window)
surname_entry.grid(row=2, column=1, pady=3, padx=3)

regisration_lable = Label(window, text='Regisration', width=20)
regisration_lable.grid(row=3, column=0, pady=3, padx=3)

regisration_entry = Entry(window)
regisration_entry.grid(row=3, column=1, pady=3, padx=3)

type_lable = Label(window, text='Type of service', width=20)
type_lable.grid(row=4, column=0, pady=3, padx=3)

type_entry = Entry(window)
type_entry.grid(row=4, column=1, pady=3, padx=3)

date_lable = Label(window, text='Date', width=20)
date_lable.grid(row=5, column=0, pady=3, padx=3)

date_entry = Entry(window)
date_entry.grid(row=5, column=1, pady=3, padx=3)

add_button = Button(window, text='ADD', command=add)   
add_button.grid(row=6, column=0, pady=3, padx=3)


#show

show_list = Listbox(window, width=70)
show_list.grid(row=1, column=2, rowspan=5)

show_button = Button(window, text='Show', command=show)
show_button.grid(row=6, column=2, pady=3, padx=3)


#update
update_lable = Label(window, text='Update', width=20)
update_lable.grid(row=7, column=0, pady=3, padx=3)

update_entry = Entry(window)
update_entry.grid(row=7, column=1, pady=3, padx=3)

update_button = Button(window, text='Update', command=update)
update_button.grid(row=8, column=0, pady=3, padx=3)

#delete
delete_lable = Label(window, text='Update', width=20)
delete_lable.grid(row=9, column=0, pady=3, padx=3)

delete_entry = Entry(window)
delete_entry.grid(row=9, column=1, pady=3, padx=3)


delete_button = Button(window, text='Delete', command=delete)
delete_button.grid(row=10, column=0, pady=3, padx=3)

#show1

show1_lable = Label(window, text='Show 1', width=20)
show1_lable.grid(row=11, column=0, pady=3, padx=3)

show1_entry = Entry(window)
show1_entry.grid(row=11, column=1, pady=3, padx=3)

show1_button = Button(window, text='Show 1', command=showone)
show1_button.grid(row=12, column=0, pady=3, padx=3)

window.mainloop()