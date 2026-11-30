from tkinter import *

import requests

API_URL = "http://127.0.0.1:5000/api/tasks"

window = Tk()

def show():
    response = requests.get(API_URL)
    data = response.json()

    show_list.delete(0, END)

    for task in data['tasks']:
        row_text = (
            f"ID {task[1]} | "
            f"{task[2]}  {task[3]}  "
            f"{task[4]}  {task[5]}"
        )

        show_list.insert(END, row_text)

def add():
    task_data = {
        'description': description_entry.get(),
        'priority': priority_entry.get(),
        'date': date_entry.get()
    }

    requests.post(API_URL, json=task_data)
    show()

def update():
    task_id = update_entry.get()

    requests.put(f"{API_URL}/{task_id}", json={'status': 'Complete'})
    show()

def delete():
    task_id = delete_entry.get()

    requests.delete(f"{API_URL}/{task_id}")
    show()
#add

entry_lable = Label(window, text="Enter in task details")
entry_lable.grid(row=0, column=0, columnspan=2)

description_label = Label(window, text= 'Description')
description_label.grid(row=1, column=0, pady=3, padx=3)

description_entry = Entry(window)
description_entry.grid(row=1, column=1, pady=3, padx=3)

priority_label = Label(window, text= 'Priority')
priority_label.grid(row=2, column=0, pady=3, padx=3)

priority_entry = Entry(window)
priority_entry.grid(row=2, column=1, pady=3, padx=3)

date_label = Label(window, text= 'Date')
date_label.grid(row=3, column=0, pady=3, padx=3)

date_entry = Entry(window)
date_entry.grid(row=3, column=1, pady=3, padx=3)

add_button = Button(window, text= "ADD", command=add)
add_button.grid(row=4, column=0)


#show
show_list = Listbox(window, width=60)
show_list.grid(row=1, column=2, rowspan=3)

show_button = Button(window, text='Show', command=show)
show_button.grid(row=4, column=2)

#update

update_label = Label(window, text='Update status')
update_label.grid(row=5, column=0, pady=3, padx=3)

update_id_label = Label(window, text= 'Update')
update_id_label.grid(row=6, column=0, pady=3, padx=3)

update_entry = Entry(window)
update_entry.grid(row=6, column=1, pady=3, padx=3)

update_button = Button(text= "Update", command=update)
update_button.grid(row=6, column=2)

#delete
delete_label = Label(window, text='Delete status')
delete_label.grid(row=7, column=0, pady=3, padx=3)

delete_id_label = Label(window, text= 'Delete')
delete_id_label.grid(row=8, column=0, pady=3, padx=3)

delete_entry = Entry(window)
delete_entry.grid(row=8, column=1, pady=3, padx=3)

delete_button = Button(text= "Delete", command=delete)
delete_button.grid(row=8, column=2)
window.mainloop()

