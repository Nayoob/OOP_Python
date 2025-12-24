import re 

class AtmMachine:
    def __init__(self):
        print(id(self))
        self.pin = 0
        self.balance = 0

    def __str__(self):
        return f"${self.pin},{self.balance}"
    
    def showMenu(self):
        status = int(input("Enter corrosponding Number to proceeed further\n"
        "1.Check balance\n" 
        "2.Create account\n" 
        "3.Update pin\n" 
        "4.withdraw Balance\n"
        "5.Press any other key to Exit()\n"))

        if status == 1:
            self.checkBalance()
        elif status == 2:
            self.createAcc()
        elif status == 3:
            self.updatePin()
        elif status == 4:
            self.withdrawBalance()
        else:
            exit()

    def checkBalance(self):
        if self.balance > 0:
            print(f"total balance in you account is ${self.balance}")
            self.showMenu()
        else:
            print("You dont have any balance Create an account")
            self.showMenu()
        

    def createAcc(self):
        self.balance =  int(input("Enter the ammount of money"))
        i = 0 
        while i < 3:
            ppin = input("Enter you pin 4 digits")
            if len(ppin) == 4 and re.fullmatch(r"\d{4}", ppin):
              self.pin = int(ppin)
              print("Account created Successfully..")
              self.showMenu()
              return
            else:
                print("Invalid pin Try again....")
                i += 1
        print("Too many failed attemtp account cant be created")
             

    def updatePin(self):
        pin = int(input("Enter prev pin"))
        if pin == self.pin:
            newPin = int(input("Enter your new pin"))
            self.pin = newPin
            print("Pin updated successfully...")
            self.showMenu()
        else:
            print("Invalid previouse Pin")
            self.showMenu()


    def withdrawBalance(self):
        pinstatus = int(input("Enter you pin"))
        if pinstatus == self.pin:
            balanceToWidraw = int(input("Enter the ammount of money"))
            if balanceToWidraw <= self.balance:
                self.balance = self.balance - balanceToWidraw
                print("Balance deducted from account..")
                self.showMenu()
            else:
                print("Ullo samja hay kia ???")
        else:
            print("Try again ...") 
            self.showMenu()
        
p1 = AtmMachine()
print(id(p1))
p2 = AtmMachine()
print(id(p2))
# p1.showMenu() 
# atmmachine.showmenu(p1)       
print(p1 , p2)

# self is the current object in python 