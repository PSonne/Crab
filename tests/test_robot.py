from src.robot import Robot

def test_robot_creation():
    robot = Robot()

    assert robot.x == 0
    assert robot.y == 0