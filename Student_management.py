import tkinter as tk
from tkinter import messagebox

students = []

def add_student():
    name = name_entry.get()
    roll = roll_entry.get()

    if name == "" or roll == "":
        messagebox.showwarning("Error","Enter all fields")
        return

    data = f"{roll} - {name}"
    students.append(data)
    listbox.insert(tk.END,data)

    name_entry.delete(0,tk.END)
    roll_entry.delete(0,tk.END)


def delete_student():
    selected = listbox.curselection()

    if selected == ():
        messagebox.showwarning("Error","Select student")
        return

    index = selected[0]
    listbox.delete(index)
    students.pop(index)


root = tk.Tk()
root.title("Student Management System")
root.geometry("400x400")

tk.Label(root,text="Roll No").pack()
roll_entry = tk.Entry(root)
roll_entry.pack()

tk.Label(root,text="Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Button(root,text="Add Student",command=add_student).pack(pady=5)
tk.Button(root,text="Delete Student",command=delete_student).pack(pady=5)

listbox = tk.Listbox(root,width=40)
listbox.pack(pady=20)

root.mainloop()