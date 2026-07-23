from src.robot import Robot

def test_robot_creation():
    robot = Robot()

    assert robot.x == 0
    assert robot.y == 0
    
def test_robot_forward():
    robot = Robot()
    
    robot.move_forward()
    
    assert robot.x == 0
    assert robot.y == 1
    
def test_robot_backward():
    robot = Robot()
    
    robot.move_backward()
    
    assert robot.x == 0
    assert robot.y == -1
    
def test_robot_left():
    robot = Robot()
    
    robot.move_left()
    
    assert robot.x == -1
    assert robot.y == 0
    
def test_robot_right():
    robot = Robot()
    
    robot.move_right()
    
    assert robot.x == 1
    assert robot.y == 0
    
def test_robot_multiMovement01():
    robot = Robot()
    
    robot.move_forward()
    robot.move_left()
    
    assert robot.x == -1
    assert robot.y == 1
    
def test_robot_multiMovement02():
    robot = Robot()
    
    robot.move_left()
    robot.move_left()
    robot.move_backward()
    robot.move_right()
    
    assert robot.x == -1
    assert robot.y == -1
    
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