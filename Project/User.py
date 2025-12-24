from abc import ABC , abstractmethod

class User(ABC):
    def __init__(self , name , cmsId):
        self.__name = name
        self.__cmsId = cmsId
    
    def getName(self):
        return self.__name
    
    def getId(self):
        return self.__cmsId
    
    def setName(self,name):
        if isinstance(name,str):
            self.__name = name
        else:
            print(f"{name} is not valid name..")

    def setId(self,cmsid):
        if isinstance(cmsid,int) and len(str(cmsid)) == 5:
            self.__cmsId = cmsid
        else:
            print(f'{cmsid} is not a Valid id...')
        
    @abstractmethod
    def getDetails(self):
        pass

class Student(User):
    def __init__(self, name, cmsId):
        super().__init__(name, cmsId)
        self.courses = []
        
    def enrolled_Course(self):
        print("Enrolled courses...")
        for course in self.courses:
            print(f'Course Code:{course.courseCode}, Course Title:{course.title}') 

    def getDetails(self):
        print(f'Name:{self.getName()}')
        print(f'CMS_ID:{self.getId()}')
        self.enrolled_Course()
        

class Instructor(User):
    def __init__(self, name, cmsId, salary):
        super().__init__(name, cmsId)
        self.__salary = salary
        self.courses = []
    
    def getSalary(self):
        return f'${self.__salary}'
    
    def setSalary(self,ammount):
        self.__salary = ammount
    
    def assigned_Course(self):
        print("Instructor Assigned Courses..")
        for course in self.courses:
            print(f'Course Code:{course.courseCode}')
            print(f'Course title:{course.title}')
            print("______________________________")

    def getDetails(self):
        print(f'Instructor Name:{self.getName()}')
        print(f'Instructor id:{self.getId()}')
        print(f'Instructor Salary:{self.getSalary()}')
        self.assigned_Course()

class Course:
    def __init__(self,courseCode,courseTitle,instObj):
        self.courseCode = courseCode
        self.title = courseTitle
        self.Instructor = instObj
        instObj.courses.append(self)
        self.Students = []
        
    def addStudent(self,student):
        if student not in self.Students:
            self.Students.append(student)
            student.courses.append(self)

        else:
            print(f"{student.getName()} is Already Enrolled.")

    def set_instructor(self,name):
        if self.Instructor.getName() != name:
            self.Instructor = name
        else:
            print(f"{name} is already Instructor of the course")

    def get_Student_Names(self):
        names = []
        for stdObj in self.Students:
            names.append(stdObj.getName())
        return names

    def course_Info(self):
        print(f'Course Code:{self.courseCode}')
        print(f'Course Title:{self.title}')
        print(f'Course Instructor:{self.Instructor}')
        print(f'Students Enrolled:{self.get_Student_Names()}')


student1  = Student("Sufyan", 68934)
student2  = Student("Ali", 68935)
student3  = Student("Ahmed", 68936)
student4  = Student("Zain", 68937)
student5  = Student("Hassan", 68938)
student6  = Student("Usman", 68939)
student7  = Student("Bilal", 68940)
student8  = Student("Ayesha", 68941)
student9  = Student("Sara", 68942)
student10 = Student("Fatima", 68943)

ins1 = Instructor("Shahzaman","234",3000)
ins2 = Instructor("Qayoom",'246',4000)
ins3 = Instructor("kadooo",'123',7000)
ins4 = Instructor("Tehmina",'890',12000)

c1 = Course('PHY-223',"physics",ins1)
c2 = Course('CPC-332',"Compiler Construction",ins2)
c3 = Course('DSA-345','Data Structure',ins4)



c1.addStudent(student1)
c1.addStudent(student2)
c1.addStudent(student3)
c1.addStudent(student4)


c2.addStudent(student3)
c2.addStudent(student4)
c2.addStudent(student5)
c2.addStudent(student6)



c3.addStudent(student1)
c3.addStudent(student6)
c3.addStudent(student7)
c3.addStudent(student8)
c3.addStudent(student9)
c3.addStudent(student10)

# student1.getDetails()

c1.course_Info()
print("______________________________")
c2.course_Info()
print("______________________________")
c3.course_Info()
print("______________________________")

print(ins1.getName(),ins1.getId(),ins1.getSalary())

student1.enrolled_Course()
student6.enrolled_Course()


ins4.getDetails()