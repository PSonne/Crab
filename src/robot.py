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
    
    def move_forward(self): ## refactored move forward according to direction
        match self.__direction:
            case "NORTH":
                self.__y += 1
            case "WEST":
                self.__x -= 1
            case "SOUTH":
                self.__y -= 1
            case "EAST":
                self.__x += 1
    
    def move_backward(self): ##refactored move backward according to direction
        match self.__direction:
                    case "NORTH":
                        self.__y -= 1
                    case "WEST":
                        self.__x += 1
                    case "SOUTH":
                        self.__y += 1
                    case "EAST":
                        self.__x -= 1
        
    def turn_right(self):
        match self.__direction:
            case "NORTH":
                self.__direction = "EAST"
            case "EAST":
                self.__direction = "SOUTH"
            case "SOUTH":
                self.__direction = "WEST"
            case "WEST":
                self.__direction = "NORTH"
                
    def turn_left(self):
            match self.__direction:
                case "NORTH":
                    self.__direction = "WEST"
                case "WEST":
                    self.__direction = "SOUTH"
                case "SOUTH":
                    self.__direction = "EAST"
                case "EAST":
                    self.__direction = "NORTH"