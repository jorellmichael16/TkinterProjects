import tkinter as tk
from tkinter import ttk, messagebox

FILE_PATH = r"C:\Users\Jorell\Downloads\Codelab Assessment True\studentMarks.txt"
all_records = []   # holds every processed record so the search can filter it


def read_file():
    """Read the file and build the list of records."""
    try:
        with open(FILE_PATH, "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        messagebox.showerror("Error", f"Could not find:\n{FILE_PATH}")
        return False

    all_records.clear()
    for line in lines[1:]:
        if not line.strip():
            continue
        fields = line.strip().split(",")
        Total = sum(int(g) for g in fields[2:5])
        total = sum(int(g) for g in fields[2:6])
        percent = total / 160 * 100
        result = "A" if percent >= 70 else "B" if percent >= 60 else "C" if percent >= 40 else "F"
        all_records.append(fields[:9] + [Total, f"{percent:.1f}%", result])
    return True


def show_records(records):
    """Clear the table and display the given records."""
    tree.delete(*tree.get_children())
    for rec in records:
        tree.insert("", tk.END, values=rec)


def load_records():
    if read_file():
        search_var.set("")          # reset search box
        show_records(all_records)


def search(*args):
    """Filter by student ID or name as the user types."""
    query = search_var.get().strip().lower()
    matches = [r for r in all_records
               if query in str(r[0]).lower() or query in str(r[1]).lower()]
    show_records(matches)

def highest_percent():
    """Filter by the highest percent"""
    if not all_records:
        if not read_file():
            return
    search_var.set("")
    show_records(sorted(all_records, key=lambda r: r[6], reverse=True))

def lowest_percent():
    """Filter by the lowest percent"""
    if not all_records:
        if not read_file():
            return
    search_var.set("")
    show_records(sorted(all_records, key=lambda r: r[6], reverse=False))

    

# ---------- Window ----------
root = tk.Tk()
root.title("Student Records")
root.geometry("950x500")

# ---------- Left: button panel ----------
sidebar = tk.Frame(root, bg="#2c3e50", width=180)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)       # keep the fixed width

btn_style = {"bg": "#3498db", "fg": "white", "activebackground": "#2980b9",
             "activeforeground": "white", "relief": "flat",
             "font": ("Arial", 11, "bold"), "cursor": "hand2"}

tk.Button(sidebar, text="Student records", command=load_records,
          **btn_style).pack(fill="x", padx=15, pady=(20, 10), ipady=6)

tk.Button(sidebar, text="Highest Grade", command=highest_percent, 
          **btn_style).pack(fill="x", padx=15, pady=(20, 10), ipady=6)

tk.Button(sidebar, text="Lowest Grade", command=lowest_percent, 
          **btn_style).pack(fill="x", padx=15, pady=(20, 10), ipady=6)

tk.Button(sidebar, text="Exit", command=root.destroy,
          **{**btn_style, "bg": "#e74c3c", "activebackground": "#c0392b"}
          ).pack(fill="x", padx=15, pady=10, ipady=6)

# ---------- Right: search bar + table ----------
main = tk.Frame(root)
main.pack(side="right", fill="both", expand=True)

search_frame = tk.Frame(main)
search_frame.pack(fill="x", padx=10, pady=(10, 0))

tk.Label(search_frame, text="Search:").pack(side="left")
search_var = tk.StringVar()
search_var.trace_add("write", search)          # runs on every keystroke
tk.Entry(search_frame, textvariable=search_var).pack(side="left", fill="x",
                                                    expand=True, padx=5)

columns = ("id", "name", "grade1", "grade2", "grade3", "exam /100",
           "course total /60", "percent", "result")
tree = ttk.Treeview(main, columns=columns, show="headings",
                    displaycolumns=("id", "name", "course total /60", "exam /100", "percent", "result"))
for c in columns:
    tree.heading(c, text=c.capitalize())
    tree.column(c, width=70, anchor="center")
tree.column("name", width=150, anchor="w")
tree.pack(fill="both", expand=True, padx=10, pady=10)

root.mainloop()