class Person:
    
    def __init__(self,name , age):
        self.__name = name
        self.age = age

    def getName(self):
        return self.__name
    
    def setName(self,name):
        if isinstance(name , str) and len(name) >= 5:
            self.__name = name
        else:
            return "nikal lauroo"


p1 = Person("jabbar", 23)

print(p1._Person__name)
