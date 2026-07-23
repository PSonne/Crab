class Robot:
    def __init__(self): ## self refers to the current instance of the object
        self.__x = 0 ## name magling to protect access with __ (python doesn't have real encapsulation), calling parameter .name allows to set a value to the object (here X = 0)
        self.__y = 0
        
    @property ## defining a getter for x so it's accessible from outside
    def x(self):
        return self.__x
    @property ##defining a read only access for Y too
    def y(self):
        return self.__y
    
    def move_forward(self):
        pass
    
    def move_backward(self):
        pass
    
    def move_left(self):
        pass
    
    def move_right(self):
        pass

robot01 = Robot()
print(robot01.x)
print(robot01.y)