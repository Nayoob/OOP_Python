class User:

    def __init__(self, name , cmsid , address):
        self.name = name
        self.id = cmsid
        self.address = address

    def changeDetails(self , name , cms , add):
        if isinstance(name , str):
            self.name = name
        else:
            print("Name should be in string formate")
            
        if  isinstance(cms , int) and len(str(cms)) <= 5:
            self.id = cms
        else:
            print(f"{cms} this aint the proper cms!")

    def __str__(self):
        return f"{self.name} , {self.id} , {self.address}"
    

class Student(User):

    def __init__(self, name, cmsid, address , *courses):
        super().__init__(name, cmsid, address)
        if len(courses) > 4 :
            raise ValueError("Max four courses are allowed")
        self.courses = courses

    def showcourses(self):
        for i in self.courses:
            print(i.name)
    
    def __str__(self):
        courses = " , ".join(course.name for course in self.courses)
        return f'Student Details: {super().__str__()}, Courses Enrolled: {courses}'
    
    def changeCourses(self , *updatedCourses):
        self.courses = list(updatedCourses)
        print("courses updated....")


class Courses:
    def __init__(self, name):
        self.name = name 
    
    def __str__(self):
        return self.name

c1 = Courses("Compiler construction")
c2 = Courses("Automata")
c3 = Courses("Mern stack")
c4 = Courses("Devops Bootcamp")

std1 = Student("sufyan",68934,"Quetta", c3,c4)
std2 = Student("jabbar" , 68944, "islamabad", c1)

# std1.showcourses()
print(std1)
print(std2)

std1.changeCourses(c2 , c3)

print(std1)
print(std2)

        
        