import mysql.connector
from tkinter import *
from tkinter import messagebox, ttk

# ---- YOUR DATABASE CONNECTION (UNCHANGED) ----
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="KL713402",
    database="company"
)
cursor = db.cursor()


# ---- TKINTER FUNCTIONS (UI wrapper using SAME SQL) ----

def add_employee():
    name = name_entry.get()
    dept = dept_entry.get()
    salary = salary_entry.get()

    sql = "INSERT INTO employees(name,department,salary) VALUES(%s,%s,%s)"
    val = (name, dept, salary)

    cursor.execute(sql, val)
    db.commit()

    messagebox.showinfo("Success", "Employee Added")
    clear_fields()
    view_employee()


def view_employee():
    for row in table.get_children():
        table.delete(row)

    cursor.execute("SELECT * FROM employees")
    data = cursor.fetchall()

    for row in data:
        table.insert("", END, values=row)


def update_employee():
    eid = id_entry.get()
    salary = salary_entry.get()

    sql = "UPDATE employees SET salary=%s WHERE id=%s"
    val = (salary, eid)

    cursor.execute(sql, val)
    db.commit()

    messagebox.showinfo("Success", "Updated Successfully")
    clear_fields()
    view_employee()


def delete_employee():
    eid = id_entry.get()

    sql = "DELETE FROM employees WHERE id=%s"
    val = (eid,)

    cursor.execute(sql, val)
    db.commit()

    messagebox.showinfo("Success", "Deleted Successfully")
    clear_fields()
    view_employee()


def clear_fields():
    id_entry.delete(0, END)
    name_entry.delete(0, END)
    dept_entry.delete(0, END)
    salary_entry.delete(0, END)


# ---- UI DESIGN ----

root = Tk()
root.title("Employee Management System")
root.geometry("700x500")

Label(root, text="Employee ID").pack()
id_entry = Entry(root)
id_entry.pack()

Label(root, text="Name").pack()
name_entry = Entry(root)
name_entry.pack()

Label(root, text="Department").pack()
dept_entry = Entry(root)
dept_entry.pack()

Label(root, text="Salary").pack()
salary_entry = Entry(root)
salary_entry.pack()

Button(root, text="Add Employee", command=add_employee).pack(pady=5)
Button(root, text="Update Salary", command=update_employee).pack(pady=5)
Button(root, text="Delete Employee", command=delete_employee).pack(pady=5)
Button(root, text="Refresh List", command=view_employee).pack(pady=5)


# ---- TABLE ----
table = ttk.Treeview(root, columns=("ID","Name","Dept","Salary"), show="headings")
table.heading("ID", text="ID")
table.heading("Name", text="Name")
table.heading("Dept", text="Department")
table.heading("Salary", text="Salary")

table.pack(fill=BOTH, expand=True)

view_employee()

root.mainloop()