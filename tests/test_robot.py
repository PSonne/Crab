from src.robot import Robot

## test 1
def test_robot_creation():
    robot = Robot()

    assert robot.x == 0
    assert robot.y == 0
   
def test_direction():
    robot = Robot()
    
    assert robot.direction == "NORTH"
    
def test_robot_turnsRight01():
    robot = Robot()
    robot.turn_right()
    
    assert robot.direction == "EAST"
  
def test_robot_turnsRight02():
    robot = Robot()
    robot.turn_right()
    robot.turn_right()
    
    assert robot.direction == "SOUTH"
  
def test_robot_turnsLeft01():
    robot = Robot()
    robot.turn_left()
    
    assert robot.direction == "WEST"
   
def test_robot_moveForward_refactor01():
    robot = Robot()
    robot.turn_left()
    robot.move_forward()
    
    assert robot.direction == "WEST"
    assert robot.x == -1
   
def test_robot_moveForward_refactor02():
    robot = Robot()
    robot.turn_left()
    print(robot.direction)
    robot.turn_left()
    print(robot.direction)
    robot.turn_left()
    print(robot.direction)
    robot.move_forward()
    robot.move_forward()
    
    
    assert robot.direction == "EAST"
    assert robot.x == 2
  
def test_robot_moveBackward_refactor01():
    robot = Robot()
    robot.turn_right()
    print(robot.direction)
    
    assert robot.direction == "EAST"
  
def test_robot_moveBackward_refactor02():
    robot = Robot()
    robot.turn_right()
    print(robot.direction)
    robot.turn_right()
    print(robot.direction)
    
    assert robot.direction == "SOUTH"
   
def test_robot_moveBackward_refactor03():
    robot = Robot()
    robot.turn_right()
    print(robot.direction)
    robot.turn_right()
    print(robot.direction)
    robot.turn_right()
    print(robot.direction)
    
    assert robot.direction == "WEST"