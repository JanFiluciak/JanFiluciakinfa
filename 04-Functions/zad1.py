import math
def distance(x1,y1,x2,y2):
    d=math.sqrt((x2-x1) ** 2 + (y2-y1) ** 2) 
    return round(d,2) 

print(distance(0,0,1,1))
print(distance(2,3,7,15))
print(distance(-2,1,3,-4))