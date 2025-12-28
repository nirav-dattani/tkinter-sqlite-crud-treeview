import tkinter as tk
import sqlite3 as sql
from tkinter import messagebox, ttk

# ---------------- DATABASE ---------------- #
conn = sql.connect("test.db")
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS entry(
        name TEXT,
        mbl TEXT
    )
""")
conn.commit()

# ---------------- FUNCTIONS ---------------- #

def insert_data():
    name = fname_entry.get().strip()
    mobile = mbl_entry.get().strip()

    if name == "" or mobile == "":
        messagebox.showerror("Validation Error", "Name and Mobile cannot be empty")
        return

    cursor.execute(
        "INSERT INTO entry (name, mbl) VALUES (?, ?)",
        (name, mobile)
    )
    conn.commit()

    messagebox.showinfo("Success", "Record inserted successfully")
    clear_fields()
    display_data()


def update_data():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Selection Error", "Please select a record to update")
        return

    rowid = tree.item(selected, "values")[0]
    name = fname_entry.get().strip()
    mobile = mbl_entry.get().strip()

    if name == "" or mobile == "":
        messagebox.showerror("Validation Error", "Name and Mobile cannot be empty")
        return

    cursor.execute(
        "UPDATE entry SET name=?, mbl=? WHERE rowid=?",
        (name, mobile, rowid)
    )
    conn.commit()

    messagebox.showinfo("Updated", "Record updated successfully")
    clear_fields()
    display_data()


def delete_data():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Selection Error", "Please select a record to delete")
        return

    rowid = tree.item(selected, "values")[0]

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this record?"
    )
    if confirm:
        cursor.execute("DELETE FROM entry WHERE rowid=?", (rowid,))
        conn.commit()

        messagebox.showinfo("Deleted", "Record deleted successfully")
        clear_fields()
        display_data()


def display_data():
    for row in tree.get_children():
        tree.delete(row)

    cursor.execute("SELECT rowid, name, mbl FROM entry")
    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)


def select_item(event):
    selected = tree.focus()
    if not selected:
        return

    values = tree.item(selected, "values")
    fname_entry.delete(0, tk.END)
    mbl_entry.delete(0, tk.END)

    fname_entry.insert(0, values[1])
    mbl_entry.insert(0, values[2])


def clear_fields():
    fname_entry.delete(0, tk.END)
    mbl_entry.delete(0, tk.END)
    fname_entry.focus()

# ---------------- UI ---------------- #

root = tk.Tk()
root.title("Student Entry Management System")
root.geometry("850x520")
root.resizable(False, False)

# -------- Title -------- #
title_lbl = tk.Label(
    root,
    text="Student Entry Management System",
    font=("Arial", 18, "bold"),
    fg="navy"
)
title_lbl.pack(pady=10)

# -------- Input Frame -------- #
input_frame = tk.LabelFrame(root, text="Student Details", padx=10, pady=10)
input_frame.pack(fill="x", padx=20)

tk.Label(input_frame, text="Name:", font=("Arial", 11)).grid(row=0, column=0, sticky="w", pady=5)
fname_entry = tk.Entry(input_frame, width=30)
fname_entry.grid(row=0, column=1, pady=5, padx=10)

tk.Label(input_frame, text="Mobile:", font=("Arial", 11)).grid(row=1, column=0, sticky="w", pady=5)
mbl_entry = tk.Entry(input_frame, width=30)
mbl_entry.grid(row=1, column=1, pady=5, padx=10)

# -------- Button Frame -------- #
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Insert", width=12, command=insert_data).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Update", width=12, command=update_data).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Delete", width=12, command=delete_data).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="Clear",  width=12, command=clear_fields).grid(row=0, column=3, padx=5)

# -------- Treeview Frame -------- #
tree_frame = tk.LabelFrame(root, text="Stored Records", padx=10, pady=10)
tree_frame.pack(fill="both", expand=True, padx=20, pady=10)

cols = ("ID", "Name", "Mobile")
tree = ttk.Treeview(tree_frame, columns=cols, show="headings")

for col in cols:
    tree.heading(col, text=col)
    tree.column(col, width=200, anchor="center")

tree.column("ID", width=80)  # smaller ID column
tree.pack(fill="both", expand=True)

tree.bind("<ButtonRelease-1>", select_item)

display_data()

root.mainloop()
conn.close()
