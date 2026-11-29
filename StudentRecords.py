import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk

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
        search_var.set("")        # reset search box
        sort_var.set("none")       # reset radiobutton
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
    sort_var.set("none")
    best = max(all_records, key=lambda r: float(r[7].strip("%")))
    show_records([best])

def lowest_percent():
    """Filter by the lowest percent"""
    if not all_records:
        if not read_file():
            return
    search_var.set("")
    sort_var.set("none")
    lowest = min(all_records, key=lambda r: float(r[7].strip("%")))
    show_records([lowest])

def sort_ascending():
    """Filter by the lowest percent"""
    if not all_records:
        if not read_file():
            return
    search_var.set("")
    show_records(sorted(all_records, key=lambda r: float(r[7].strip("%")), reverse=True))


def sort_descending():
    """Filter by the lowest percent"""
    if not all_records:
        if not read_file():
            return
    search_var.set("")
    show_records(sorted(all_records, key=lambda r: float(r[7].strip("%"))))

def add_student():
    sid = add_vars["ID"].get().strip()
    name = add_vars["Name"].get().strip()
    grades = [add_vars[k].get().strip() for k in ("Grade 1", "Grade 2", "Grade 3", "Exam")]

    if not sid or not name or not all(g.isdigit() for g in grades):
        messagebox.showerror("Error", "Fill in every field. Grades must be whole numbers.")
        return
    if "," in sid or "," in name:
        messagebox.showerror("Error", "ID and name can't contain commas.")
        return
    if not read_file():
        return
    if any(str(r[0]) == sid for r in all_records):
        messagebox.showerror("Error", f"ID {sid} already exists.")
        return

    # make sure the new line starts on its own row
    with open(FILE_PATH, "r") as f:
        needs_newline = not f.read().endswith("\n")
    with open(FILE_PATH, "a") as f:
        if needs_newline:
            f.write("\n")
        f.write(",".join([sid, name] + grades) + "\n")

    for var in add_vars.values():
        var.set("")
    show_form(None)
    load_records()


def delete_student():
    sid = del_vars["ID"].get().strip()
    name = del_vars["Name"].get().strip().lower()

    if not sid or not name:
        messagebox.showerror("Error", "Enter both the ID and the full name.")
        return
    try:
        with open(FILE_PATH, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        messagebox.showerror("Error", f"Could not find:\n{FILE_PATH}")
        return

    kept = lines[:1]            # keep the header row
    removed = 0
    for line in lines[1:]:
        fields = line.strip().split(",")
        if len(fields) >= 2 and fields[0].strip() == sid and fields[1].strip().lower() == name:
            removed += 1
        else:
            kept.append(line)

    if removed == 0:
        messagebox.showinfo("Not found", "No student matches that ID and name.")
        return
    if not messagebox.askyesno("Confirm", "Delete this student?"):
        return

    with open(FILE_PATH, "w") as f:
        f.writelines(kept)

    for var in del_vars.values():
        var.set("")
    show_form(None)
    load_records()

FIELD_INDEX = {"Name": 1, "Grade 1": 2, "Grade 2": 3, "Grade 3": 4, "Exam": 5}


def update_student():
    sid = upd_vars["ID"].get().strip()
    name = upd_vars["Name"].get().strip().lower()
    field = upd_vars["Field"].get()
    new_value = upd_vars["New value"].get().strip()

    if not sid and not name:
        messagebox.showerror("Error", "Enter the student ID and/or full name.")
        return
    if field not in FIELD_INDEX:
        messagebox.showerror("Error", "Choose what you want to update.")
        return
    if not new_value:
        messagebox.showerror("Error", "Enter the new value.")
        return
    if field == "Name" and "," in new_value:
        messagebox.showerror("Error", "The name can't contain commas.")
        return
    if field != "Name" and not new_value.isdigit():
        messagebox.showerror("Error", "Grades must be whole numbers.")
        return

    try:
        with open(FILE_PATH, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        messagebox.showerror("Error", f"Could not find:\n{FILE_PATH}")
        return

    # find the matching line(s): ID and/or name, whichever were filled in
    matches = []
    for i, line in enumerate(lines[1:], start=1):
        fields = line.strip().split(",")
        if len(fields) < 6:
            continue
        if sid and fields[0].strip() != sid:
            continue
        if name and fields[1].strip().lower() != name:
            continue
        matches.append(i)

    if not matches:
        messagebox.showinfo("Not found", "No student matches that ID and/or name.")
        return
    if len(matches) > 1:
        messagebox.showerror("Error", "More than one student matches. Enter the ID as well.")
        return

    i = matches[0]
    fields = lines[i].strip().split(",")
    fields[FIELD_INDEX[field]] = new_value
    lines[i] = ",".join(fields) + "\n"

    with open(FILE_PATH, "w") as f:
        f.writelines(lines)

    for var in upd_vars.values():
        var.set("")
    show_form(None)
    load_records()


def show_form(form):
    """Show one form under the table (or none if form is None)."""
    add_form.pack_forget()
    delete_form.pack_forget()
    update_form.pack_forget()
    if form is not None:
        form.pack(side="bottom", fill="x", padx=40, pady=(0, 15), before=tree)
    
# ---------- Window ----------
root = tk.Tk()
root.title("Student Records")
root.geometry("950x500")
root.resizable(False, False)

# ---------- Left: button panel ----------
sidebar = tk.Frame(root, bg="#2c3e50", width=180)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)       # keep the fixed width

btn_style = {"bg": "#3498db", "fg": "white", "activebackground": "#008000",
             "activeforeground": "white", "font": ("Arial", 11, "bold"), "cursor": "hand2"}

tk.Button(sidebar, text="Student records", command=load_records,
          **btn_style).pack(fill="x", padx=15, pady=(20, 10), ipady=6)

tk.Button(sidebar, text="Highest Grade", command=highest_percent, 
          **btn_style).pack(fill="x", padx=15, pady=(20, 10), ipady=6)

tk.Button(sidebar, text="Lowest Grade", command=lowest_percent, 
          **btn_style).pack(fill="x", padx=15, pady=(20, 10), ipady=6)

tk.Button(sidebar, text="Add Student", command=lambda: show_form(add_form),
          **btn_style).pack(fill="x", padx=15, pady=(10, 5), ipady=6)

tk.Button(sidebar, text="Delete Student", command=lambda: show_form(delete_form),
          **btn_style).pack(fill="x", padx=15, pady=(10, 5), ipady=6)

tk.Button(sidebar, text="Update Student", command=lambda: show_form(update_form),
          **btn_style).pack(fill="x", padx=15, pady=(10, 5), ipady=6)

tk.Button(sidebar, text="Exit", command=root.destroy,
          **{**btn_style, "bg": "#e74c3c", "activebackground": "#c0392b"}
          ).pack(fill="x", padx=15, pady=10, ipady=6)

# ---------- Right: search bar + table ----------
main = tk.Frame(root)
main.pack(side="right", fill="both", expand=True)

search_frame = tk.Frame(main)
search_frame.pack(padx=10, pady=(10, 0))

background1 = tk.PhotoImage(file=r"C:\Users\Jorell\Downloads\Codelab Assessment True\office.png")
bg_label2 = tk.Label(main, image=background1)
bg_label2.place( x=0, y=0, relwidth=1, relheight=1)
bg_label2.lower()


sort_var= tk.StringVar(value="none")
tk.Radiobutton(search_frame, text="ascending", variable=sort_var, value="asc",
               command=sort_ascending).pack(side="right", padx=(0, 5))
tk.Radiobutton(search_frame, text="descending", variable=sort_var, value="desc", 
               command=sort_descending).pack(side="right", padx=(0,5))

tk.Label(search_frame, text="Search:").pack(side="left")
search_var = tk.StringVar()
search_var.trace_add("write", search)          # runs on every keystroke
search_entry1 = tk.Entry(search_frame, textvariable=search_var, width=40)
search_entry1.pack(side="left",  padx=5)

columns = ("id", "name", "grade1", "grade2", "grade3", "exam /100",
           "course total /60", "percent", "result")
tree = ttk.Treeview(main, columns=columns, show="headings",
                    displaycolumns=("id", "name", "course total /60", "exam /100", "percent", "result"))
for c in columns:
    tree.heading(c, text=c.capitalize())
    tree.column(c, width=70, anchor="center")
tree.column("name", width=150, anchor="w")
tree.pack(fill="both", expand=True, padx=40, pady=(20, 10))

# ---------- Add form ----------
add_form = tk.Frame(main, bg="white", bd=1, relief="solid")
add_vars = {}
for i, label in enumerate(["ID", "Name", "Grade 1", "Grade 2", "Grade 3", "Exam"]):
    tk.Label(add_form, text=label, bg="white").grid(row=0, column=i, padx=4, pady=(6, 0))
    add_vars[label] = tk.StringVar()
    tk.Entry(add_form, textvariable=add_vars[label],
             width=18 if label == "Name" else 7).grid(row=1, column=i, padx=4, pady=(0, 6))
tk.Button(add_form, text="Add", command=add_student).grid(row=1, column=6, padx=4, pady=(0, 6))
tk.Button(add_form, text="Cancel", command=lambda: show_form(None)).grid(row=1, column=7, padx=4, pady=(0, 6))

# ---------- Delete form (ID + full name only) ----------
delete_form = tk.Frame(main, bg="white", bd=1, relief="solid")
del_vars = {}
for i, label in enumerate(["ID", "Full name"]):
    tk.Label(delete_form, text=label, bg="white").grid(row=0, column=i, padx=4, pady=(6, 0))
    key = "Name" if label == "Full name" else "ID"
    del_vars[key] = tk.StringVar()
    tk.Entry(delete_form, textvariable=del_vars[key],
             width=25 if key == "Name" else 10).grid(row=1, column=i, padx=4, pady=(0, 6))
tk.Button(delete_form, text="Delete", bg="#e74c3c", fg="white",
          command=delete_student).grid(row=1, column=2, padx=4, pady=(0, 6))
tk.Button(delete_form, text="Cancel", command=lambda: show_form(None)).grid(row=1, column=3, padx=4, pady=(0, 6))

# ---------- Update form ----------
update_form = tk.Frame(main, bg="white", bd=1, relief="solid")
upd_vars = {}

for i, (key, label, width) in enumerate([("ID", "ID", 8), ("Name", "Full name", 16)]):
    tk.Label(update_form, text=label, bg="white").grid(row=0, column=i, padx=4, pady=(6, 0))
    upd_vars[key] = tk.StringVar()
    tk.Entry(update_form, textvariable=upd_vars[key],
             width=width).grid(row=1, column=i, padx=4, pady=(0, 6))

tk.Label(update_form, text="Update", bg="white").grid(row=0, column=2, padx=4, pady=(6, 0))
upd_vars["Field"] = tk.StringVar()
ttk.Combobox(update_form, textvariable=upd_vars["Field"], values=list(FIELD_INDEX),
             state="readonly", width=9).grid(row=1, column=2, padx=4, pady=(0, 6))

tk.Label(update_form, text="New value", bg="white").grid(row=0, column=3, padx=4, pady=(6, 0))
upd_vars["New value"] = tk.StringVar()
tk.Entry(update_form, textvariable=upd_vars["New value"],
         width=14).grid(row=1, column=3, padx=4, pady=(0, 6))

tk.Button(update_form, text="Update", command=update_student).grid(row=1, column=4, padx=4, pady=(0, 6))
tk.Button(update_form, text="Cancel", command=lambda: show_form(None)).grid(row=1, column=5, padx=4, pady=(0, 6))

root.mainloop()