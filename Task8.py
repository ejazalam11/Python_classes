def student_registration_system():
    registered_students = set()
    new_applicants = set()

    while True:
        print("\n--- Student Registration System ---")
        print("1. Add a new applicant")
        print("2. Register an applicant")
        print("3. Show all registered students")
        print("4. Remove a student")
        print("5. Exit")

        choice = input("Enter choice (1-5): ")

        # 1. Add a new applicant
        if choice == "1":
            name = input("Enter applicant name: ").strip()
            if name in new_applicants or name in registered_students:
                print("⚠️ Applicant already exists!")
            else:
                new_applicants.add(name)
                print(f"✅ {name} added to new applicants.")

        # 2. Register an applicant
        elif choice == "2":
            name = input("Enter applicant name to register: ").strip()
            if name in registered_students:
                print("⚠️ Student already registered!")
            elif name in new_applicants:
                registered_students.add(name)
                new_applicants.remove(name)
                print(f"✅ {name} has been registered.")
            else:
                print("❌ Applicant not found in new applicants.")

        # 3. Show all registered students
        elif choice == "3":
            if registered_students:
                print("\n📋 Registered Students:")
                for student in registered_students:
                    print("-", student)
            else:
                print("⚠️ No students registered yet.")

        # 4. Remove a student
        elif choice == "4":
            name = input("Enter student name to remove: ").strip()
            if name in registered_students:
                registered_students.remove(name)
                print(f"🗑️ {name} has been removed from registered students.")
            else:
                print("❌ Student not found in registered list.")

        # 5. Exit
        elif choice == "5":
            print("👋 Exiting system. Goodbye!")
            break

        else:
            print("⚠️ Invalid choice! Please enter 1-5.")
