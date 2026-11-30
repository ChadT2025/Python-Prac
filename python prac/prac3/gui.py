from tkinter import *

import requests

API_URL = 'http://127.0.0.1:5000/api/books'

window = Tk()

#show
def show():
    response = requests.get(API_URL)
    data = response.json()

    show_list.delete(0, END)

    for book in data['books']:
        row_text = (
            f'ID: {book[1]}  '
            f'{book[2]} {book[3]}  '
            f'{book[4]}  '
            f'{book[5]}  {book[6]}'
        )

        show_list.insert(END, row_text)

def show_borrowed():
    response = requests.get(API_URL + "/borrowed")
    data = response.json()

    show_list.delete(0, END)

    for book in data['books']:
        row_text = (
            f'ID: {book[1]}  '
            f'{book[2]} {book[3]}  '
            f'{book[4]}  '
            f'{book[5]}  {book[6]}'
            )

        show_list.insert(END, row_text)
        

show_lable = Label(window, text='List of Loans')
show_lable.grid(row=19, column=2, columnspan=2)

show_list = Listbox(window, width=60)
show_list.grid(row=20, column=0)

show_button = Button(window, text='Show all', command=show)
show_button.grid(row=21, column=0)

show_loans_button = Button(window, text='active loans', command=show_borrowed)
show_loans_button.grid(row=22, column=0, columnspan=2)

#add

def add():
    student_data = {
        'name': name_entry.get(),
        'surname': surname_entry.get(),
        'bookname': book_entry.get(),
        'bookdate': date_entry.get()
    }

    requests.post(API_URL, json=student_data)

    show()

enrty_label = Label(window, text='enter in Loan information')
enrty_label.grid(row=0, column=0)

name_enrty_lable = Label(window, text='name')
name_enrty_lable.grid(row=1, column=0)

name_entry = Entry(window)
name_entry.grid(row=1, column=1)

surname_enrty_lable = Label(window, text='surname')
surname_enrty_lable.grid(row=2, column=0)

surname_entry = Entry(window)
surname_entry.grid(row=2, column=1)

book_enrty_lable = Label(window, text='Book')
book_enrty_lable.grid(row=3, column=0)

book_entry = Entry(window)
book_entry.grid(row=3, column=1)

date_enrty_lable = Label(window, text='date')
date_enrty_lable.grid(row=4, column=0)

date_entry = Entry(window)
date_entry.grid(row=4, column=1)

add_button = Button(window, text='ADD', command=add)
add_button.grid(row=4, column=0)

#update

def update():
    book_id = update_entry.get()

    requests.put(f"{API_URL}/{book_id}", json={'status': 'Returned'})
    show()

update_enrty_lable = Label(window, text='Update status')
update_enrty_lable.grid(row=5, column=0)

update_enrty_lable = Label(window, text='Update')
update_enrty_lable.grid(row=6, column=0)

update_entry = Entry(window)
update_entry.grid(row=6, column=1)

update_button = Button(window, text='Update', command=update)
update_button.grid(row=7, column=0)


window.mainloop()