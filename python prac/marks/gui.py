from tkinter import *

import requests

API_URL = "http://127.0.0.1:5000/api/students"

window = Tk()

def show_all():
    response = requests.get(API_URL)

    data = response.json()

    show_list.delete(0, END)

    for student in data['students']:
        row_text = (
            f"ID: {student[0]} | "
            f"{student[1]}  {student[2]} "
            f"{student[3]}  Mark -{student[4]}"
        )

        show_list.insert(END, row_text)

    status_label.config(text="List updated!")

def add_one():
    student_data = {
        'name': name_entry.get(),
        'surname': surname_entry.get(),
        'email': email_entry.get(),
        'mark': int(mark_entry.get())
    }

    requests.post(API_URL, json=student_data)

    show_all()

def update_mark():
    student_id = update_studentid_entry.get()
    new_mark = int(update_mark_entry.get())

    requests.put(f"{API_URL}/{student_id}", json={"mark": int(new_mark)})

    show_all()

def delete_one():
    student_id = delete_ID_entry.get()

    requests.delete(f"{API_URL}/{student_id}")
    show_all()

def clear():
    show_list.delete(0, END)
    name_entry.delete(0, END)
    surname_entry.delete(0, END)
    email_entry.delete(0, END)
    mark_entry.delete(0, END)
    delete_ID_entry.delete(0, END)
    update_mark_entry.delete(0, END)
    update_studentid_entry.delete(0, END)

#Showll button

show_all_button = Button(window, text="Show All", command=show_all, bg='#00FF00', fg='white').grid(row=13,column=0, pady=10)


#add Student

add_lable = Label(window, text="Add a New Student").grid(row=0, column=1, columnspan=3)
name_lable = Label(window, text="Name", bg="black", fg="white", width=8).grid(row=1, column=0, pady=3, padx=3)
name_entry = Entry(window)
name_entry.grid(row=1, column=1)
surname_lable = Label(window, text="Surname", bg="black", fg="white", width=8).grid(row=2, column=0, pady=3, padx=3)
surname_entry = Entry(window)
surname_entry.grid(row=2, column=1)
email_lable = Label(window, text="Email", bg="black",fg="white", width=8).grid(row=3, column=0, pady=3, padx=3)
email_entry = Entry(window)
email_entry.grid(row=3, column=1)
mark_lable = Label(window, text="Mark", bg="black", fg="white", width=8).grid(row=4, column=0, pady=3, padx=3)
mark_entry = Entry(window)
mark_entry.grid(row=4, column=1)
add_button = Button(window, text="add", command=add_one, bg='red', fg='white').grid(row=5, column=0)

#update
update_student_lable = Label(window, text="Update").grid(row=6, column=0, columnspan=3)
update_lable = Label(window, text="Student ID", bg='black',fg='white').grid(row=7, column=0, pady=3, padx=3)
update_studentid_entry = Entry(window)
update_studentid_entry.grid(row=7, column=1)
update_mark_lable = Label(window, text="New Mark", bg='black',fg='white').grid(row=8, column=0, pady=3, padx=3)
update_mark_entry = Entry(window)
update_mark_entry.grid(row=8, column=1)
update_button = Button(window, text="Update", command=update_mark, bg='red', fg='white').grid(row=9, column=0)

#delete
delete_lable = Label(window, text="Delete").grid(row=10, column=0, columnspan=2)
delete_id_lable = Label(window, text="Student ID", bg='black', fg='white').grid(row=11, column=0, pady=3, padx=3)
delete_ID_entry = Entry(window)
delete_ID_entry.grid(row=11, column=1)
dete_button = Button(window, text="Delete", command=delete_one, bg='red', fg='white').grid(row=12, column=0)

#showall
show_list = Listbox(window, width=60, bg='black', fg='white')
show_list.grid(row=0, column=8, rowspan=13, sticky="nsew", padx=10, pady=5)

#status
status_label = Label(window, text="")
status_label.grid(row=15, column=0, pady=5)

#clear button
clear_button = Button(window, text='Clear', command=clear, bg='#00FF00', fg='red').grid(row=13, column=1, pady=4)

window.mainloop()