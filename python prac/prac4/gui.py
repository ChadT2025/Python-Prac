from tkinter import *
import requests

API_URL = " http://127.0.0.1:5000/api/exspenses"

window = Tk()

def show():
    response = requests.get(API_URL)
    data = response.json()

    show_list.delete(0,END)

    for exspense in data['exspenses']:
        row_text = (
            f"ID {exspense[1]} |  "
            f"{exspense[2]}   {exspense[3]}  "
            f"R{exspense[4]}   Date: {exspense[5]}  "
        )

        show_list.insert(END, row_text)

def total():
    response = requests.get(f"{API_URL}/total")
    data = response.json()

    show_list.delete(0, END)

    total_amount = data["exspenses"]

    show_list.insert(END, f"Total exspenses: R{total_amount}")

def add():
    exspenses_data = {
        'description': description_entry.get(),
        'category': category_entry.get(),
        'amount': amount_entry.get(),
        'date' : date_entry.get()
    }

    requests.post(API_URL, json=exspenses_data)

    show()

enter_lable = Label(window, text='Enter in exspense')
enter_lable.grid(row=0, column=0, pady=3, padx=3)

description_lable = Label(window, text='Description')
description_lable.grid(row=1, column=0, pady=3, padx=3)

description_entry = Entry(window)
description_entry.grid(row=1, column=1, pady=3, padx=3)

category_lable = Label(window, text='Category')
category_lable.grid(row=2, column=0, pady=3, padx=3)

category_entry = Entry(window)
category_entry.grid(row=2, column=1, pady=3, padx=3)

amount_lable = Label(window, text='Amount')
amount_lable.grid(row=3, column=0, pady=3, padx=3)

amount_entry = Entry(window)
amount_entry.grid(row=3, column=1, pady=3, padx=3)

date_lable = Label(window, text='Date')
date_lable.grid(row=4, column=0, pady=3, padx=3)

date_entry = Entry(window)
date_entry.grid(row=4, column=1, pady=3, padx=3)

add_button = Button(window, text='ADD', command=add)
add_button.grid(row=5, column=0, pady=3, padx=3)

show_list = Listbox(window, width=60)
show_list.grid(row=1, column=2, rowspan=4, padx=5)

show_button = Button(window, text='SHOW', command=show)
show_button.grid(row=7, column=0, pady=3, padx=3)

total_button = Button(window, text='TOTAL', command=total)
total_button.grid(row=8, column=0, pady=3, padx=3)

window.mainloop()