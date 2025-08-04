import mysql.connector
import socket

def check_mysql_port(host='127.0.0.1', port=3306, timeout=3):
    try:
        sock = socket.create_connection((host, port), timeout=timeout)
        sock.close()
        print(f"Port {port} is open, MySQL should be accessible.")
        return True
    except socket.error as e:
        print(f"Can't reach MySQL on port {port}. Reason: {e}")
        return False

def connect_db():
    try:
        print("Step 3: Attempting DB connection...")
        conn = mysql.connector.connect(
            host="127.0.0.1",
            port=3306,
            user="root",
            password="",  # Change if you have a password
            database="college",
            connection_timeout=5,
            use_pure=True
        )
        print("Step 4: Connected to MySQL!")
        return conn
    except mysql.connector.Error as err:
        print("MySQL error:", err)
        raise
    except Exception as e:
        print("Unexpected error:", e)
        raise

def add_student(cursor, conn):
    try:
        roll = int(input("Enter Roll Number: "))
        name = input("Enter Name: ").strip()
        age = int(input("Enter Age: "))
        cursor.execute("INSERT INTO students (roll, name, age) VALUES (%s, %s, %s)", (roll, name, age))
        conn.commit()
        print("Student added successfully.\n")
    except mysql.connector.IntegrityError:
        print("Roll number already exists.\n")
    except Exception as e:
        print("Error adding student:", e, "\n")

def view_students(cursor):
    try:
        cursor.execute("SELECT * FROM students")
        rows = cursor.fetchall()
        if rows:
            print("\n Student List:")
            for row in rows:
                print(f"Roll: {row[0]}, Name: {row[1]}, Age: {row[2]}")
            print()
        else:
            print("No student records found.\n")
    except Exception as e:
        print("Error viewing students:", e, "\n")

def update_student(cursor, conn):
    try:
        roll = int(input("Enter Roll Number to update: "))
        cursor.execute("SELECT * FROM students WHERE roll = %s", (roll,))
        student = cursor.fetchone()
        if student:
            name = input(f"Enter new name [{student[1]}]: ").strip() or student[1]
            age_input = input(f"Enter new age [{student[2]}]: ").strip()
            age = int(age_input) if age_input else student[2]
            cursor.execute("UPDATE students SET name = %s, age = %s WHERE roll = %s", (name, age, roll))
            conn.commit()
            print("Student updated successfully.\n")
        else:
            print("Student not found.\n")
    except Exception as e:
        print("Error updating student:", e, "\n")

def delete_student(cursor, conn):
    try:
        roll = int(input("Enter Roll Number to delete: "))
        cursor.execute("DELETE FROM students WHERE roll = %s", (roll,))
        conn.commit()
        if cursor.rowcount > 0:
            print("Student deleted successfully.\n")
        else:
            print("Student not found.\n")
    except Exception as e:
        print("Error deleting student:", e, "\n")

def show_menu():
    print("\n \n **College Student Management System with DBMS**")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit\n")

def main():
    print("Step 1: Starting script...")

    # Step 2: Check port availability first
    if not check_mysql_port():
        print("Exiting program because MySQL port is not accessible.")
        input("Press Enter to exit...")
        return

    try:
        conn = connect_db()
    except Exception:
        print("Exiting program due to database connection error.")
        input("Press Enter to exit...")
        return

    cursor = conn.cursor()

    try:
        while True:
            show_menu()
            choice = input("Enter your choice (1-5): ").strip()

            if choice == "1":
                add_student(cursor, conn)
            elif choice == "2":
                view_students(cursor)
            elif choice == "3":
                update_student(cursor, conn)
            elif choice == "4":
                delete_student(cursor, conn)
            elif choice == "5":
                print("👋 Exiting... Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.\n")

    except Exception as e:
        print("Unexpected error in main loop:", e)

    finally:
        cursor.close()
        conn.close()
        print("Database connection closed.\n")

    input("Press Enter to exit...")

if __name__ == "__main__":
    main()
