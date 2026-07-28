import tkinter as tk
from tkinter import ttk, messagebox

# ------------------ Main Window -----------------
root = tk.Tk()
root.title("Library Management System")
root.geometry("850x500")
root.resizable(False, False)

# ------------------ Data ------------------
books = []

# ------------------ Functions ------------------

def clear():
    entry_id.delete(0, tk.END)
    entry_title.delete(0, tk.END)
    entry_author.delete(0, tk.END)
    entry_year.delete(0, tk.END)

def add_book():
    if entry_id.get()=="" or entry_title.get()=="" or entry_author.get()=="" or entry_year.get()=="":

        messagebox.showwarning("Warning","Please fill all fields")
        return

    data = [entry_id.get(), entry_title.get(),
            entry_author.get(), entry_year.get()]

    books.append(data)
    tree.insert("", tk.END, values=data)
    clear()

def delete_book():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning("Warning","Select a book")
        return

    tree.delete(selected[0])

def update_book():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning("Warning","Select a book")
        return

    tree.item(selected[0], values=(
        entry_id.get(),
        entry_title.get(),
        entry_author.get(),
        entry_year.get()
    ))
    clear()

def show_all():
    tree.delete(*tree.get_children())

    for book in books:
        tree.insert("", tk.END, values=book)

def search_book():
    keyword = search_entry.get().lower()

    tree.delete(*tree.get_children())

    for book in books:
        if keyword in book[1].lower():
            tree.insert("", tk.END, values=book)

def select_book(event):
    selected = tree.focus()

    values = tree.item(selected, "values")

    if values:
        clear()
        entry_id.insert(0, values[0])
        entry_title.insert(0, values[1])
        entry_author.insert(0, values[2])
        entry_year.insert(0, values[3])

# ------------------ Labels ------------------

tk.Label(root,text="Book ID").place(x=20,y=20)
tk.Label(root,text="Book Title").place(x=20,y=60)
tk.Label(root,text="Author").place(x=20,y=100)
tk.Label(root,text="Year").place(x=20,y=140)

entry_id=tk.Entry(root,width=25)
entry_title=tk.Entry(root,width=25)
entry_author=tk.Entry(root,width=25)
entry_year=tk.Entry(root,width=25)

entry_id.place(x=120,y=20)
entry_title.place(x=120,y=60)
entry_author.place(x=120,y=100)
entry_year.place(x=120,y=140)

# ------------------ Buttons ------------------

tk.Button(root,text="Add Book",width=15,
command=add_book,bg="green",fg="white").place(x=20,y=200)

tk.Button(root,text="Update",width=15,
command=update_book,bg="blue",fg="white").place(x=160,y=200)

tk.Button(root,text="Delete",width=15,
command=delete_book,bg="red",fg="white").place(x=300,y=200)

tk.Button(root,text="Show All",width=15,
command=show_all,bg="orange").place(x=20,y=250)

# ------------------ Search ------------------

tk.Label(root,text="Search").place(x=20,y=320)

search_entry=tk.Entry(root,width=20)
search_entry.place(x=90,y=320)

tk.Button(root,text="Search",
command=search_book).place(x=240,y=316)

# ------------------ Table ------------------

columns=("Book ID","Title","Author","Year")

tree=ttk.Treeview(root,columns=columns,show="headings")

for col in columns:
    tree.heading(col,text=col)
    tree.column(col,width=120)

tree.place(x=420,y=20,width=400,height=430)

tree.bind("<ButtonRelease-1>",select_book)

root.mainloop()