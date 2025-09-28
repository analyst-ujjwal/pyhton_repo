import json            # For saving & loading students
# ---------------------  Student class ----------------------------------
class Student:
    # constructor
    def __init__(self, name, age, roll_no, marks):
        self.name = name
        self.age = age
        self.roll_no = roll_no
        self.marks = marks
    # Display Values
    def display_details(self):
        print(f"Name =  {self.name}")               # f is used to insert int inside{}
        print(f"Age =  {self.age}")
        print(f"Roll No. = , {self.roll_no}")
        print(f"Marks = , {self.marks}")

    def __str__(self):
        return f"Student ({self.name}, Roll No: {self.roll_no})"       #Convert into string
    
    def to_dict(self):                                              #convert into dict for json 
        return{
            "name": self.name,
            "age": self.age,
            "roll_no": self.roll_no,
            "marks": self.marks
        }
    
    def from_dict(data):                                             # Load data from from json 
        return Student(data["name"], data["age"], data["roll_no"], data["marks"])
    

    
class StudentManager:                                                   #Manager class

    def __init__(self, filename="student.json"):                        #Empty list of students
        self.filename = filename                                        #File where students are stored
        self.Students = []
        self.load_students()                                            #Load data when program starts

        # Save all students into JSON file
    def save_student(self):
        with open(self.filename,"w") as f:
            json.dump([s.to_dict() for s in self.Students],f, indent=4)

        # Load students from JSON file (if file exists)
    def load_students(self):
        try:
            with open(self.filename, "r") as f:
                data = json.load(f)                                      # read JSON data
                   # convert JSON list → Student objects
                self.Students = [Student.from_dict(s) for s in data]
        except FileNotFoundError:
            # If file doesn't exist, start with empty list
            self.Students = []
    
          #Add new students
    def add(self, student):                                           
        self.Students.append(student)
        print(f" {student} added successfully!")

    def display_all(self):                                              #Display details of all students
        if not self.Students:
            print("No Students available.")
        else: 
            print("\n All Students\n")
            for s in self.Students:
                s.display_details()
                print("-" * 20)
                
    def search_student(self, roll_no):                                   #Search student with roll no.
        for student in self.Students:
            if student.roll_no ==roll_no:
                print(f"✅ Student found (Roll No: {roll_no})")
                student.display_details()
                return student
        print(f"\n ❌ Student with Roll no:{roll_no} NOT FOUND")
        return None
    
    def update_student(self, roll_no , name = None, age=None, marks= None):     #Update student
        #Update student by using roll no.
        student = self.search_student(roll_no)
        if student:
            if name:
                student.name = name
            if age:
                student.age = age
            if marks:
                student.marks = marks
            print(f"✏️  {student} UPDATED successfully!")
            student.display_details()
        else:
            print(f"❌  UPDATE failed: No student with roll no. {roll_no}.")

    def delete_student(self, roll_no):
        #Delete student using roll no.
        student =self.search_student(roll_no)
        if student:
            self.Students.remove(student)
            print(f"🗑️ (Roll No. {roll_no}) DELETED succesfully!")
        else:
            print(f"❌ DELETE FAILED: No student with Roll No: {roll_no}.")

def menu():
    manager = StudentManager()

    while True:
        print("\n =======Student Manager=======")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Students")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Ext")

        choice = input("Enter your choice:")

        if choice == "1":
            name = input("Enter name:")
            age = int(input("Enter age:"))
            roll_no = int(input("Enter roll no. :"))
            marks = int(input("Enter marks:"))
            student = Student(name, age,roll_no,marks)
            manager.add(student)
        elif choice == "2":
            manager.display_all()
        elif choice == "3":
            roll_no = int(input("Enter roll no. to search:"))
            manager.search_student(roll_no)
        elif choice =="4":
            roll_no = int(input("Enter roll no. to update:"))
            name = input("Enter new name ( or press ENTER to skip):")
            age = int(input("Enter new age (or press ENTER to skip):"))
            marks = int(input("Enter new marks (or press ENTER to skip):"))
            manager.update_student(
                    roll_no,
                    name if name else None,
                    age if age else None,
                    marks if marks else None,
                )
        elif choice == "5":
            roll_no = int(input("Enter roll no. to DELETE:"))
            manager.delete_student(roll_no)
        elif choice == "6":
            print("👋Exiting Student Manger. GoodBye!")
        else:
            print("⚠️ Invalid choice. Try again.")


manager = StudentManager()
s1 = Student("Ujjwal Kumar", 20, 101, 89)
manager.add(s1)
if __name__ == "__main__":
    menu()



# s1 = Student("Ujjwal Kumar", 20, 101, 89)
# s2 = Student("Harshit", 24, 22 , 78)

# manager = StudentManager()
# manager.add(s1)
# manager.add(s2)
# manager.display_all()
# manager.search_student(28)              #Return value of s1
# manager.search_student(2)               #Returns Not Found 
# manager.update_student(22, "Aryan", 25,98)          # Update student
# manager.display_all()
# manager.delete_student(22)
# manager.display_all()