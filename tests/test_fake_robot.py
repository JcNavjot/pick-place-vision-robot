# Import FakeRobot Module
from src.pick_place.fake_robot import FakeRobot

# Test Initial state
def test_initial_state():

    robot = FakeRobot()

    assert robot.current_pose is None
    assert robot.gripper_holding is False
    assert robot.emergency_stop_active is False

# Test if the robot moves to the requested pose.
def test_move_to_pose():

    robot = FakeRobot()
    pose = (200, -75, 70, 30)

    result = robot.move_to_pose(pose)

    assert result is True
    assert robot.current_pose == pose

# Test if robot moves if emergencey stop is active.
def test_move_to_pose_with_emergency_stop():

    # Create object fo FakeRobot class
    robot = FakeRobot()
    robot.emergency_stop_active = True

    result = robot.move_to_pose((200, -75, 20, 30))

    assert result is False
    assert robot.current_pose is None

# Test if the gripper is closed
def test_close_gripper():
    
    robot = FakeRobot()

    result = robot.close_gripper()

    assert result is True
    assert robot.is_gripper_holding() is True

# Test if the gripper is opened
def test_open_gripper():
    
    robot = FakeRobot()
    robot.close_gripper()

    result = robot.open_gripper()

    assert result is True
    assert robot.is_gripper_holding() is False

# Test the operations of test gripper when emergency stop is active
def test_gripper_operations_with_emergency_stop():
    
    robot = FakeRobot()
    robot.emergency_stop_active = True

    close_result = robot.close_gripper()
    open_result = robot.open_gripper()

    assert close_result is False
    assert open_result is False
    assert robot.is_gripper_holding() is False

# Check if the emergency stop is active or not. 
def test_is_emergency_stop_active():
    
    robot = FakeRobot()

    assert robot.is_emergency_stop_active() is False

    # Turn on emergency 
    robot.emergency_stop_active = True

    assert robot.is_emergency_stop_active() is True


