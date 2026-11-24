import tkinter as tk
from tkinter import ttk, messagebox
with open(r"C:\Users\jorel_\Downloads\Codelab Assessment\studentMarks.txt", "r") as file:
    student_mark = file.readlines()

def load_records():
    try:
        for line in student_mark:
            fields = line.split(",")
            tree.insert("", tk.END, values=fields)

        mainframe.pack_forget()
        recordsframe.pack(fill="both", expand=True)
    except FileNotFoundError:
        messagebox.showerror("Error", f"could not find {student_mark}")

def go_back():
    recordsframe.pack_forget()
    mainframe.pack(fill="both", expand=True)


root = tk.Tk()
root.title("Students Record")
root.geometry("400x400")
root.resizable(False, False)

mainframe = tk.Frame(root)
mainframe.pack(fill="both")

title_label = tk.Label(root, text="Records")
title_label.pack(pady=10)

button1 = tk.Button(mainframe, text="Student records", command=load_records)
button1.pack(pady=10)

recordsframe = tk.Frame(root)
root.title("Records")
columns= ("id", "name", "grade", "grade", "grade", "grade")

tree = ttk.Treeview(recordsframe, columns=columns, show="headings")

tree.pack(fill="both", expand=True, padx=10, pady=10)

button3 = tk.Button(recordsframe, text="<--", command=go_back)
button3.pack(side="top", anchor="nw")

root.mainloop()