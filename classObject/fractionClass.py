class fraction:
    def __init__(self,num , den):
        self.num = num
        self.den = den

    def __str__(self):
        return "{}/{}".format(self.num , self.den)
    
    def __add__(self , other):
        numer = self.num * other.den + self.den * other.num
        denum = self.den * other.den
        return f'{numer}/{denum}'
    
    def __sub__(self , other):
        numer = self.num * other.den - self.den * other.num
        denum = self.den * other.den
        return f'{numer}/{denum}'
    
    def __mul__(self , other):
        numer = self.num * other.num
        denum = self.den * other.den
        return f'{numer}/{denum}'   

    def __truediv__(self , other):
        numer = self.num * other.den
        denum = self.den * other.num
        return f"{numer}/{denum}"
    

x = fraction(3,4)
x1 = fraction(1,2)
print(x + x1)
print(x - x1)
print(x * x1)
print(x / x1)