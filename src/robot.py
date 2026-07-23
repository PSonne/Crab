class Robot:
    def __init__(self): ## self refers to the current instance of the object
        self.__x = 0 ## name magling to protect access with __ (python doesn't have real encapsulation), calling parameter .name allows to set a value to the object (here X = 0)
        
    @property ## defining a getter
    def x(self):
        return self.__x

robot01 = Robot()
print(robot01.x)

robot01.x = 5 ## fails because pseudo-encapsulated property is safe(ish)