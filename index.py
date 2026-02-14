import mysql.connector

# ---------- DB CONNECTION ----------
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Mathesh@481",
    database="studentdb",
)

cursor = db.cursor()


# ---------- FUNCTIONS ----------

def add_student():
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    dept = input("Enter department: ")
    marks = int(input("Enter marks: "))

    sql = "INSERT INTO students (name, age, department, marks) VALUES (%s,%s,%s,%s)"
    values = (name, age, dept, marks)

    cursor.execute(sql, values)
    db.commit()

    print("✅ Student Added Successfully")


def view_students():
    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()

    print("\nID | Name | Age | Dept | Marks")
    print("-----------------------------------")

    for row in data:
        print(row)


def update_student():
    sid = int(input("Enter Student ID to update: "))
    marks = int(input("Enter new marks: "))

    sql = "UPDATE students SET marks=%s WHERE id=%s"
    cursor.execute(sql, (marks, sid))
    db.commit()

    print("✅ Updated Successfully")


def delete_student():
    sid = int(input("Enter Student ID to delete: "))

    sql = "DELETE FROM students WHERE id=%s"
    cursor.execute(sql, (sid,))
    db.commit()

    print("❌ Deleted Successfully")


# ---------- MENU ----------
while True:
    print("\n====== Student Management System ======")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Marks")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        break
    else:
        print("Invalid choice!")
