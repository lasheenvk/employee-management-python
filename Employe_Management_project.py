import mysql.connector
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="KL713402",
    database="company"
)

cursor = db.cursor()

def add_employee():
    name = input("Enter name: ")
    dept = input("Enter department: ")
    salary = input("Enter salary: ")

    sql = "INSERT INTO employees(name,department,salary) VALUES(%s,%s,%s)"
    val = (name, dept, salary)

    cursor.execute(sql, val)
    db.commit()
    print("\ Employee Added")

def view_employee():
    cursor.execute("SELECT * FROM employees")
    data = cursor.fetchall()

    print("\n--- Employee List ---")
    for row in data:
        print(row)

def update_employee():
    eid = input("Enter Employee ID to update: ")
    salary = input("Enter new salary: ")

    sql = "UPDATE employees SET salary=%s WHERE id=%s"
    val = (salary, eid)

    cursor.execute(sql, val)
    db.commit()
    print("\ Updated Successfully")

def delete_employee():
    eid = input("Enter Employee ID to delete: ")

    sql = "DELETE FROM employees WHERE id=%s"
    val = (eid,)

    cursor.execute(sql, val)
    db.commit()
    print(" Deleted Successfully")

while True:

    print("\n====== EMPLOYEE SYSTEM ======")
    print("1 Add Employee")
    print("2 View Employees")
    print("3 Update Employee")
    print("4 Delete Employee")
    print("5 Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_employee()

    elif choice == "2":
        view_employee()

    elif choice == "3":
        update_employee()

    elif choice == "4":
        delete_employee()

    elif choice == "5":
        break

    else:
        print(" Invalid Choice")
        