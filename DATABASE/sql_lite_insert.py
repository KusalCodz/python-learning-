import sqlite3
import tkinter as tk
from tkinter import messagebox


root = tk.Tk()
root.geometry('500x500')

lbl_name = tk.Label(root, text="Name")
lbl_age = tk.Label(root, text="Age")
lbl_email = tk.Label(root, text="Email")

txtb_name = tk.Entry(root)
txtb_age = tk.Entry(root)
txtb_email = tk.Entry(root)




def insert():
    name = str(txtb_name.get())
    age = str(txtb_age.get())
    email = str(txtb_email.get())

    try:

        conn = sqlite3.connect('database.db')
        curser = conn.cursor()
        query = "INSERT INTO users (name, age, email) VALUES (?, ?, ?)"
        curser.execute(query,(name,age,email))
        conn.commit()
        conn.close()
        messagebox.showinfo("Successful Insertion",)

    except sqlite3.Error as error:
        messagebox.showerror("Error",error)

btn_insert = tk.Button(root, text="Insert",command=insert)

lbl_name.grid(row=0, column=0, padx=5, pady=5)
lbl_age.grid(row=1, column=0, padx=5, pady=5)
lbl_email.grid(row=2, column=0, padx=5, pady=5)
txtb_name.grid(row=0, column=1, padx=5, pady=5)
txtb_age.grid(row=1, column=1, padx=5, pady=5)
txtb_email.grid(row=2, column=1, padx=5, pady=5)
btn_insert.grid(row=3, column=1, padx=5, pady=5)

root.mainloop()