from __future__ import annotations
import math

class Vector2d:
    def __init__(self,x:float|int,y:float|int):
        self.x = float(x)
        self.y = float(y)
    
    def __add__(self,vector:Vector2d):
        if not isinstance(vector,Vector2d):
            raise ValueError(f"Cannot add Vector2d to {type(vector).__name__}")
        
        return Vector2d(self.x+vector.x,self.y+vector.y)
    def __sub__(self,vector:Vector2d):
        if not isinstance(vector,Vector2d):
            raise ValueError(f"Cannot subtract Vector2d from {type(vector).__name__}")
        
        return Vector2d(self.x-vector.x,self.y-vector.y)
    def __mul__(self,vector:Vector2d):
        if not isinstance(vector,Vector2d):
            raise ValueError(f"Cannot multiply Vector2d by {type(vector).__name__}")
        
        return Vector2d(self.x*vector.x,self.y*vector.y)
    def __truediv__(self,vector:Vector2d):
        if not isinstance(vector,Vector2d):
            raise ValueError(f"Cannot divide Vector2d by {type(vector).__name__}")
        
        return Vector2d(self.x/vector.x,self.y/vector.y)

    def translate(self,translation:Vector2d):
        self.x += translation.x
        self.y += translation.y

        return self
    def scale(self,scale:float|int,center:Vector2d=None):
        if not center:
            center = Vector2d(0,0)

        centerx = center.x
        centery = center.y

        relx = self.x - centerx
        rely = self.y - centery

        self.x = relx*scale + centerx
        self.y = rely*scale + centery

        return self
    def rotate(self,radian:float,axis:Vector2d=None):
        if not axis:
            axis = Vector2d(0,0)
        axisx = axis.x
        axisy = axis.y

        relx = (self.x - axisx)
        rely = (self.y - axisy)

        self.x = relx*math.cos(radian) - rely*math.sin(radian) + axisx
        self.y = relx*math.sin(radian) + rely*math.cos(radian) + axisy

        return self
    
    def __eq__(self,obj):
        if not isinstance(obj,Vector2d):
            return False
        if self.x == obj.x and self.y == obj.y:
            return True
        return False
    
    def magnitude(self):
        return math.hypot(self.x,self.y)
    def clone(self):
        return Vector2d(self.x,self.y)
    def tuple(self):
        return (self.x,self.y)
    
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

v = Vector2d(2,1)
print(v.rotate(math.radians(90)))