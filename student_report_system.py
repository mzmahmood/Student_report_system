def student_report_system():
    is_student_input = input("Are you a student? (yes/no): ").strip().lower()
    is_student = is_student_input == "yes"
    
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    height = float(input("Enter your height (in cm): "))

    subjects = ['Math', 'Urdu', 'English', 'Physics', 'Chemistry', 'Biology', 'Pak Studies']
    
    print("\nCurrent subjects:", ", ".join(subjects))
    
    input1 = input('\nWhich subject do you want to remove: ').strip().title()
    if input1 in subjects:
        subjects.remove(input1)
        print(f"{input1} removed.\nUpdated subjects: {', '.join(subjects)}")
    else:
        print(f"{input1} not found in subjects.")

    input2 = input('\nWhich subject do you want to add: ').strip().title()
    subjects.append(input2)
    print(f"{input2} added.\nUpdated subjects: {', '.join(subjects)}")

    student = {
        'is_student': is_student,
        'name': name,
        'age': age,
        'height': height,
        'subjects': ", ".join(subjects)  
    }

    print("\nFinal Student Report:")
    for key, value in student.items():
        print(f"{key}: {value}")

student_report_system()