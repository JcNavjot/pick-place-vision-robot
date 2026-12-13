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


# Check if the gripper is working properly.
def test_grip_success():

    # Create FakeRobot with a successful grip outcome
    robot = FakeRobot(grip_results=[True])

    # Call close_gripper function to get gripper status
    actual_close_gripper = robot.close_gripper()

    # Expected command result
    expected_close_gripper = True

    # Check if actual values is equal to expected value
    assert actual_close_gripper is expected_close_gripper

    # Check actual gripper feedback
    actual_gripper_feedback = robot.is_gripper_holding()
    
    # Expected gripper_feedback
    expected_gripper_feedback = True
    
    # Check gripper feedback
    assert actual_gripper_feedback is expected_gripper_feedback

# Test Multiple Grip Cases
def test_grip_failures_then_success():

    # Create FakeRobot with two failures followed by success
    robot = FakeRobot(grip_results=[False, False, True])

    # .......... First gripping attempt .............
    actual_close_gripper_1 = robot.close_gripper()

    # Expected command result
    expected_close_gripper_1 = True

    # Check if actual values is equal to expected value
    assert actual_close_gripper_1 is expected_close_gripper_1
    
    # Check actual gripper feedback
    actual_gripper_feedback_1 = robot.is_gripper_holding()

    # Expected gripper_feedback
    expected_gripper_feedback_1 = False

    # Check gripper feedback
    assert actual_gripper_feedback_1 is expected_gripper_feedback_1

    # ...... Second gripping attempt .............
    actual_close_gripper_2 = robot.close_gripper()
    
    # Expected command result
    expected_close_gripper_2 = True

    # Check if actual values is equal to expected value
    assert actual_close_gripper_2 is expected_close_gripper_2
    
    # Check actual gripper feedback
    actual_gripper_feedback_2 = robot.is_gripper_holding()

    # Expected gripper_feedback
    expected_gripper_feedback_2 = False

    # Check gripper feedback
    assert actual_gripper_feedback_2 is expected_gripper_feedback_2

    # .......... Third gripping attempt ...............
    actual_close_gripper_3 = robot.close_gripper()
        
    # Expected command result
    expected_close_gripper_3 = True

    # Check if actual values is equal to expected value
    assert actual_close_gripper_3 is expected_close_gripper_3
    
    # Check actual gripper feedback
    actual_gripper_feedback_3 = robot.is_gripper_holding()

    # Expected gripper_feedback
    expected_gripper_feedback_3 = True

    # Check gripper feedback
    assert actual_gripper_feedback_3 is expected_gripper_feedback_3

# Test case with all grip failures .. 
def test_all_grip_attempts_fail():

    # Create FakeRobot with three failed outcomes
    robot = FakeRobot(grip_results=[False, False, False])

    # .......... First gripping attempt .............
    actual_close_gripper_1 = robot.close_gripper()

    # Expected command result
    expected_close_gripper_1 = True

    # Check if actual values is equal to expected value
    assert actual_close_gripper_1 is expected_close_gripper_1
    
    # Check actual gripper feedback
    actual_gripper_feedback_1 = robot.is_gripper_holding()

    # Expected gripper_feedback
    expected_gripper_feedback_1 = False

    # Check gripper feedback
    assert actual_gripper_feedback_1 is expected_gripper_feedback_1

    # ...... Second gripping attempt .............
    actual_close_gripper_2 = robot.close_gripper()
    
    # Expected command result
    expected_close_gripper_2 = True

    # Check if actual values is equal to expected value
    assert actual_close_gripper_2 is expected_close_gripper_2
    
    # Check actual gripper feedback
    actual_gripper_feedback_2 = robot.is_gripper_holding()

    # Expected gripper_feedback
    expected_gripper_feedback_2 = False

    # Check gripper feedback
    assert actual_gripper_feedback_2 is expected_gripper_feedback_2

    # .......... Third gripping attempt ...............
    actual_close_gripper_3 = robot.close_gripper()
        
    # Expected command result
    expected_close_gripper_3 = True

    # Check if actual values is equal to expected value
    assert actual_close_gripper_3 is expected_close_gripper_3
    
    # Check actual gripper feedback
    actual_gripper_feedback_3 = robot.is_gripper_holding()

    # Expected gripper_feedback
    expected_gripper_feedback_3 = False

    # Check gripper feedback
    assert actual_gripper_feedback_3 is expected_gripper_feedback_3

    