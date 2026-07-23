class Robot:
    def __init__(self): ## self refers to the current instance of the object
        self.__x = 0 ## name magling to protect access with __ (python doesn't have real encapsulation), calling parameter .name allows to set a value to the object (here X = 0)
        self.__y = 0
        self.__direction = "NORTH"
        
    @property ## defining a getter for x so it's accessible from outside
    def x(self):
        return self.__x
    @property ##defining a read only access for Y too
    def y(self):
        return self.__y
    
    @property
    def direction(self):
        return self.__direction
    
    def move_forward(self): ## arbitrary : forward is +y
        self.__y += 1
    
    def move_backward(self):
        self.__y -= 1
    
    def move_left(self): ## arbitrary : left is -x
        self.__x -= 1
    
    def move_right(self):
        self.__x += 1

robot01 = Robot()
print(robot01.x)
print(robot01.y)

robot01.move_left()
robot01.move_backward()
robot01.move_backward()
robot01.move_right()

print(robot01.x)
print(robot01.y)