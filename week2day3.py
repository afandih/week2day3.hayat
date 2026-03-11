class Student:
    def __init__(self, name, age, major):
        self.name = name
        self.age = age
        self.major = major

    def display(self):
        print("----------- Student Profile -----------")
        print(f"Student Name : {self.name}")
        print(f"Age          : {self.age}")
        print(f"Major        : {self.major}")
        print("--------------------------------------\n")

student1 = Student("Rengin", 19, "Biomdical Engineering")
student2 = Student("Sophia", 22, "Pharmacy")
student3 = Student("Noah", 20, "Electrical Engineering")
student4 = Student ("Sara", 24,"Computer science" )


student1.display()
student2.display()
student3.display()
student4.display()