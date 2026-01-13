# Student Management
students = {}

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # 1. Add Student
    if choice == "1":
        roll = input("Enter Roll Number: ")

        if not roll.isdigit() or int(roll) <= 0:
            print("Invalid Roll Number!")
            continue

        if roll in students:
            print("Student already exists!")
            continue

        name = input("Enter Name: ")
        if not name.isalpha():
            print("Invalid Name!")
            continue

        dept = input("Enter Department: ")
        if not dept.isalpha():
            print("Inavlid Department!")
            continue

        year = input("Enter Year: ")
        if not year.isdigit() or int(year) <= 0:
            print("Invalid Year!")
            continue

        students[roll] = {
            "name": name,
            "dept": dept,
            "year": year
        }

        print("Student added successfully!")

    # 2. View All Students
    elif choice == "2":
        if not students:
            print("No students found!")
        else:
            print("\n--- Student List ---")
            for roll, s in students.items():
                print(f"Roll No: {roll}")
                print(f"Name   : {s['name']}")
                print(f"Dept   : {s['dept']}")
                print(f"Year   : {s['year']}")
                print("--------------------")

    # 3. Search Student
    elif choice == "3":
        roll = input("Enter Roll Number to search: ")

        if not roll.isdigit() or int(roll) <= 0:
            print("Error: Roll Number must be a positive integer!")
            continue

        if roll in students:
            s = students[roll]
            print("\nStudent Found:")
            print(f"Name : {s['name']}")
            print(f"Dept : {s['dept']}")
            print(f"Year : {s['year']}")
        else:
            print("Student not found!")

    # 4. Update Student
    elif choice == "4":
        roll = input("Enter Roll Number to update: ")

        if not roll.isdigit() or int(roll) <= 0:
            print("Error: Roll Number must be a positive integer!")
            continue

        if roll not in students:
            print("Student not found!")
            continue

        name = input("Enter new name: ")
        if not name.isalpha():
            print("Error: Name must contain only letters!")
            continue

        dept = input("Enter new department: ")
        if not dept.isalpha():
            print("Error: Department must contain only letters!")
            continue

        year = input("Enter new year: ")
        if not year.isdigit() or int(year) <= 0:
            print("Error: Year must be a positive integer!")
            continue

        students[roll]["name"] = name
        students[roll]["dept"] = dept
        students[roll]["year"] = year

        print("Student details updated successfully!")

    # 5. Delete Student
    elif choice == "5":
        roll = input("Enter Roll Number to delete: ")

        if not roll.isdigit() or int(roll) <= 0:
            print("Error: Roll Number must be a positive integer!")
            continue

        if roll in students:
            del students[roll]
            print("Student deleted successfully!")
        else:
            print("Student not found!")

    # 6. Exit
    elif choice == "6":
        print("Exiting program... Thank you!")
        break

    else:
        print("Invalid choice! Please try again.")
