# writing code for access specifier in python 
# student : personal info (private),academic(public),friends(protected)

class student_Personal :
    def __init__(self,Father_name, mother_name , phone ):
        self.__Father_name =Father_name 
        self.__mother_name =mother_name
        self.__phone =phone
    def __call(self):
        print("This is a private method")
        print("Protected method start with two underscores __ ")
        print("Accessing private values")

        print ("Father's Name :",self.__Father_name)
        print ("Mother's Name :",self.__mother_name)
        print ("Phone No. :",self.__phone)
        print ("End....")
    def access_private(self):
        self.__call()

class student_academic:
    def __init__(self,name,college, branch, roll , semester,cgpa):
        self.name =name 
        self.college =college
        self.branch =branch 
        self.roll =roll
        self.semester=semester
        self.cgpa=cgpa

    def display (self):

        print("Accessing public members and methods")
        print("Student Name:",self.name)
        print("College Name : ",self.college)
        print("College Branch : ",self.branch)
        print("Roll: ",self.roll)
        print("Semester : ",self.semester)
        print("CGPA: ",self.cgpa)


class student_Protected:
    def __init__(self,friend1,friend2,friend3):
        self._friend1=friend1
        self._friend2=friend2
        self._friend3=friend3

    def _Display2(self):
        print("This is a protected method ")
        print("Protected method starts with '_' ")
        print("Accessing protected members.......")
        print("Friend 1 = ",self._friend1)
        print("Friend 2 = ",self._friend2)
        print("Friend 3 = ",self._friend3)

    def access_protected(self):
            self._Display2()



student=student_academic("Sahil Singh",'UPSIFS','BTECH','2512','3','8.48')
student.display()

Student1= student_Personal("Rahul singh","Reena Singh","9978689321")
Student1.access_private()

student2= student_Protected("Vani Patel","Ravi","Nikhil")
student2.access_protected()








