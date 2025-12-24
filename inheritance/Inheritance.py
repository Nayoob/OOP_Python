# first we will do has a relation also called as aggregation 
class Person:
    def __init__(self, name , cms , major , add):
        self.name = name
        self.cms = cms
        self.major = major
        self.add = add

    def print_address(self):
        return f"city:{self.add._Address__city}\nstate:{self.add.getState()}\nhouseNumber:{self.add.houseNumber}"
        

# person has an address here 

class Address:
    def __init__(self, city , state , houseNumber):
        self.__city = city
        self.__state = state
        self.houseNumber = houseNumber

    def getState(self):
        return self.__state
    
add1 = Address("Quetta","Balochistan",112)
p1 = Person("Sufyan","68934","CS",add1)
print(p1.print_address())