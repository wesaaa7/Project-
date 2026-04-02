import json
import uuid


# -------------------- BASE CLASS --------------------
class Person:
    def __init__(self, name, age):
        self.id = str(uuid.uuid4())[:8]
        self.name = name
        self.age = age


# -------------------- STUDENT --------------------
class Student(Person):
    REQUIRED_FEES = 50000  # 50k KSh

    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course
        self.fees_paid = 0
        self.activities = []
        self.cat_marks = []
        self.exam_mark = 0

    def add_fee(self, amount):
        if self.fees_paid + amount > Student.REQUIRED_FEES:
            print("❌ Cannot exceed required fees.")
            return
        self.fees_paid += amount

    def fee_balance(self):
        return Student.REQUIRED_FEES - self.fees_paid

    def fee_status(self):
        return "Fully Paid" if self.fees_paid >= Student.REQUIRED_FEES else "Not Fully Paid"

    def add_activity(self, activity):
        self.activities.append(activity)

    def add_cat(self, mark):
        self.cat_marks.append(mark)

    def set_exam(self, mark):
        self.exam_mark = mark

    def get_coursework_avg(self):
        if len(self.cat_marks) == 0:
            return 0
        return sum(self.cat_marks) / len(self.cat_marks)

    def final_mark(self):
        return (self.get_coursework_avg() * 0.6) + (self.exam_mark * 0.4)


# -------------------- LECTURER --------------------
class Lecturer(Person):

    def add_cat_mark(self, student, mark):
        student.add_cat(mark)

    def add_exam_mark(self, student, mark):
        student.set_exam(mark)

    def complete_result(self, student):
        print(f"{student.name} Final Mark: {round(student.final_mark(), 2)}")


# -------------------- FINANCE --------------------
class Finance:

    def pay_fee(self, student, amount):
        student.add_fee(amount)


# -------------------- SECRETARY --------------------
class Secretary:

    def register_student(self, students):
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        course = input("Enter course: ")

        s = Student(name, age, course)
        students.append(s)

        print(f"✅ Student registered. ID: {s.id}")

    def remove_student(self, students, student):
        students.remove(student)
        print("✅ Student removed.")


# -------------------- REPORTS --------------------
class Reports:

    def all_students(self, students):
        print("\n=== ALL STUDENTS REPORT ===")
        for s in students:
            print(f"""
ID: {s.id}
Name: {s.name}
Course: {s.course}

--- FEES ---
Required Fees: {Student.REQUIRED_FEES}
Fees Paid: {s.fees_paid}
Balance: {s.fee_balance()}
Status: {s.fee_status()}

--- MARKS ---
CAT Marks: {s.cat_marks}
Coursework Avg: {round(s.get_coursework_avg(),2)}
Exam Mark: {s.exam_mark}
Final Mark: {round(s.final_mark(),2)}

--------------------------
""")

    def per_course(self, students):
        course = input("Enter course: ")
        print(f"\n=== STUDENTS IN {course} ===")

        for s in students:
            if s.course.lower() == course.lower():
                print(f"{s.name} - Final: {round(s.final_mark(),2)}")

    def exam_results(self, students):
        print("\n=== EXAM RESULTS ===")

        for s in students:
            if s.exam_mark > 0:
                print(f"""
Name: {s.name}
CAT Avg: {round(s.get_coursework_avg(),2)}
Exam: {s.exam_mark}
Final: {round(s.final_mark(),2)}
--------------------------
""")

    def per_activity(self, students):
        print("\n=== ACTIVITIES REPORT ===")

        for s in students:
            print(f"""
Name: {s.name}
Activities: {s.activities}
Final Mark: {round(s.final_mark(),2)}
--------------------------
""")


# -------------------- FILE MANAGER --------------------
class FileManager:

    def save(self, students):
        data = []

        for s in students:
            data.append({
                "id": s.id,
                "name": s.name,
                "age": s.age,
                "course": s.course,
                "fees_paid": s.fees_paid,
                "activities": s.activities,
                "cat_marks": s.cat_marks,
                "exam_mark": s.exam_mark
            })

        with open("students.json", "w") as f:
            json.dump(data, f)

        print("✅ Data saved.")

    def load(self):
        students = []

        try:
            with open("students.json", "r") as f:
                data = json.load(f)

                for d in data:
                    s = Student(d["name"], d["age"], d["course"])
                    s.id = d["id"]
                    s.fees_paid = d["fees_paid"]
                    s.activities = d["activities"]
                    s.cat_marks = d["cat_marks"]
                    s.exam_mark = d["exam_mark"]

                    students.append(s)
        except:
            pass

        return students


# -------------------- HELPER FUNCTION --------------------
def find_student_by_id(students, sid):
    for s in students:
        if s.id == sid:
            return s
    return None


# -------------------- MAIN PROGRAM --------------------
def main():

    students = []
    secretary = Secretary()
    lecturer = Lecturer("Lecturer", 45)
    finance = Finance()
    reports = Reports()
    file = FileManager()

    students = file.load()

    while True:

        print("\n====== STUDENT MANAGEMENT SYSTEM ======")
        print("1. Register Student")
        print("2. Remove Student")
        print("3. Pay Fees")
        print("4. Add CAT Marks")
        print("5. Add Exam Mark")
        print("6. Add Activity")
        print("7. Reports")
        print("8. Save Data")
        print("9. Exit")

        choice = input("Enter choice: ")

        # REGISTER
        if choice == "1":
            secretary.register_student(students)

        # REMOVE
        elif choice == "2":
            sid = input("Enter student ID: ")
            student = find_student_by_id(students, sid)

            if student:
                secretary.remove_student(students, student)
            else:
                print("❌ Invalid ID.")

        # PAY FEES
        elif choice == "3":
            sid = input("Enter student ID: ")
            student = find_student_by_id(students, sid)

            if student:
                amount = int(input("Enter amount: "))
                finance.pay_fee(student, amount)
                print("✅ Payment successful.")
            else:
                print("❌ Invalid ID.")

        # ADD CAT
        elif choice == "4":
            sid = input("Enter student ID: ")
            student = find_student_by_id(students, sid)

            if student:
                mark = int(input("Enter CAT mark: "))
                lecturer.add_cat_mark(student, mark)
                print("✅ CAT added.")
            else:
                print("❌ Invalid ID.")

        # ADD EXAM
        elif choice == "5":
            sid = input("Enter student ID: ")
            student = find_student_by_id(students, sid)

            if student:
                # Optional: block exam if fees not fully paid
                if student.fee_status() != "Fully Paid":
                    print("❌ Cannot add exam mark. Fees not fully paid.")
                else:
                    mark = int(input("Enter exam mark: "))
                    lecturer.add_exam_mark(student, mark)
                    print("✅ Exam mark added.")
            else:
                print("❌ Invalid ID.")

        # ADD ACTIVITY
        elif choice == "6":
            sid = input("Enter student ID: ")
            student = find_student_by_id(students, sid)

            if student:
                act = input("Enter activity: ")
                student.add_activity(act)
                print("✅ Activity added.")
            else:
                print("❌ Invalid ID.")

        # REPORTS
        elif choice == "7":
            print("\n--- REPORTS ---")
            print("1. All Students")
            print("2. Per Course")
            print("3. Exam Results")
            print("4. Activities")

            r = input("Choose report: ")

            if r == "1":
                reports.all_students(students)
            elif r == "2":
                reports.per_course(students)
            elif r == "3":
                reports.exam_results(students)
            elif r == "4":
                reports.per_activity(students)

        # SAVE
        elif choice == "8":
            file.save(students)

        # EXIT
        elif choice == "9":
            file.save(students)
            print("Exiting program...")
            break

        else:
            print("Invalid choice.")


# RUN PROGRAM
if __name__ == "__main__":
    main()
    
