students=[]
def student_information():
        full_name=input("The full name of student: ").title()
        while True:
            num=input("The registration number of student: ")
            if len(num)!=8:
                 print("The registration number should countine 8 digits")
                 continue
            dubli = False
            for student in students:
                if num == student[1]:
                    dubli=True
                    break
            if dubli:
                print("The registration number is existe")
                continue
            break
        while True:
            age=int(input("The age of student: "))
            if age < 17 or age > 100 :
                print("The age is illogical")
                continue
            break
        while True:
            mark=float(input("The mark of student: "))
            if mark < 0 or mark > 20:
                   print("The mark should be between 0 and 20")
                   continue
            break
        student=[full_name,num,age,mark]
        students.append(student)
while True:
    print("===== STUDENT MANGEMENT =====\n")
    print("1. Add Student")
    print("2. Display Student")
    print("3. Search Student")
    print("4. Exit")
    choice=int(input("Enter your choice: "))
    if choice==1:
        print("---- Add Student ---\n")
        m=int(input("What's the members of students? enter it : "))
        print("Enter the information of student: full name,registration number,age,mark\n")
        for i in range(0,m):
            student_information()
            print("====================")
    elif choice==2:
        print("---- Disply Students ----\n")
        for student in students:
            full_name,num,age,mark=student
            print("The full name of student: ",full_name)
            print("The registration number: ",num)
            print("The age of student: ",age)
            print("The mark of student: ",mark)
            print("===================")
    elif choice==3:
        print("---- Search Student ----")
        search=int(input("Enter the registration number: "))
        print("===========")
        found = False
        for student in students:
            full_name,num,age,mark=student
            if search == num:
                print("The full name of student: ",full_name)
                print("The registration number: ",num)
                print("The age of student: ",age)
                print("The mark of student: ",mark)
                found = True
                break
        else:
            print("The student doesn't exist or the registration number is false")
                
    elif choice==4:
        print("Exit")
        break
    else:
        print("Invalide choise")
    