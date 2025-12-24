import math
class point:
    
    def __init__(self , x , y):
        self.x__cord = x
        self.y__cord = y
    
    def __str__(self):
        return '<{},{}>'.format(self.x__cord , self.y__cord)
    
    #calculate the distance between two point in 2d cordinates using eucledian distance formula 
    def calcDistance(p1 , p2):
        result = (p1.x__cord - p2.x__cord)**2 + (p1.y__cord - p2.y__cord)**2
        print(math.sqrt(result))
    
    def distanceFromCenter(self):
        # return self.calcDistance(point(0,0))
        result = math.sqrt((self.x__cord)**2 + (self.y__cord)**2)
        print(result)


p1 = point(2,3)
print(p1)

p2 = point(4,3)
print(p2)

p1.calcDistance(p2)

p2.distanceFromCenter()
#point.init(p1)        