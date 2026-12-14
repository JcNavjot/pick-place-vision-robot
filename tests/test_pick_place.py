
# Import required classes
from src.pick_place.fake_robot import FakeRobot
from src.pick_place.pick_place_controller import PickPlaceController

# Simulated part provider
def fake_part_provider():
    # Return example centre coordinates and rotation angle
    return (250, 200, 30)

# Simulated part provider when no object is detected
def no_part_provider():

    # No detected object
    return None

# Test successful pick-and-place operation
def test_successful_pick_and_place():

    # 1. Create FakeRobot
    robot = FakeRobot()

    # 2. Create PickPlaceController and inject FakeRobot
    controller = PickPlaceController(robot)

    # 3. Define example poses
    approach_pose = (200, -75, 70, 30)
    pick_pose = (200, -75, 20, 30)
    place_pose = (300, 50, 20, 0)
    home_pose = (0, 0, 100, 0)

    # 4. Execute the complete pick-and-place operation
    # Actual Operation results..
    actual_operation = controller.execute_pick_and_place(fake_part_provider, approach_pose, pick_pose,
        place_pose, home_pose)

    # 5. Assert that the operation succeeded
    expected_operation = True

    assert actual_operation is expected_operation

    # 6. Verify that the robot returned home
    assert robot.current_pose == home_pose
    
    # 7. Verify that the gripper released the object
    expected_gripper_status = False

    assert robot.is_gripper_holding() is expected_gripper_status

# Test pick-and-place when all gripping attempts fail
def test_pick_and_place_grip_failure():

    # 1. Create FakeRobot with three failed grip outcomes
    robot = FakeRobot(grip_results=[False, False, False])

    # 2. Create PickPlaceController
    controller = PickPlaceController(robot)

    # 3. Define example poses
    approach_pose = (200, -75, 70, 30)
    pick_pose = (200, -75, 20, 30)
    place_pose = (300, 50, 20, 0)
    home_pose = (0, 0, 100, 0)

    # 4. Execute the complete pick-and-place operation
    actual_operation = controller.execute_pick_and_place(
        fake_part_provider,
        approach_pose,
        pick_pose,
        place_pose,
        home_pose
    )

    # 5. Expected operation result
    expected_operation = False

    # 6. Compare actual and expected results
    assert actual_operation is expected_operation

    # 7. Check that the gripper is not holding an object
    assert robot.is_gripper_holding() is False

    # 8. Check that the robot did not proceed to the placement position
    # If the gripper can't hold the object, then robot shouldn't be moving to placing position as object won't be in the gripper.
    assert robot.current_pose == pick_pose
    assert robot.current_pose != place_pose


# Test pick-and-place when emergency stop is active
def test_pick_and_place_emergency_stop():

    # 1. Create FakeRobot
    robot = FakeRobot()

    # 2. Activate emergency stop
    robot.emergency_stop_active = True
       

    # 2. Create PickPlaceController
    controller = PickPlaceController(robot)
    
    # 3. Define example poses
    approach_pose = (200, -75, 70, 30)
    pick_pose = (200, -75, 20, 30)
    place_pose = (300, 50, 20, 0)
    home_pose = (0, 0, 100, 0)

    # 5. Execute the complete operation
    actual_operation = controller.execute_pick_and_place(
            fake_part_provider,
            approach_pose,
            pick_pose,
            place_pose,
            home_pose
        )

    # 6. Check that the operation failed
    expected_operation = False

    assert actual_operation is expected_operation

    # 7. Check that the robot did not move
    assert robot.current_pose is None

    # 8. Check that the gripper is not holding an object
    expected_gripper_status = False
    
    assert robot.is_gripper_holding() is expected_gripper_status


# Test pick-and-place when emergency stop activates during movement
def test_pick_and_place_emergency_stop_during_operation():

    # 1. Define example poses
    approach_pose = (200, -75, 70, 30)
    pick_pose = (200, -75, 20, 30)
    place_pose = (300, 50, 20, 0)
    home_pose = (0, 0, 100, 0)

    # 2. Create a test robot that activates E-stop after reaching approach pose
    class EmergencyStopRobot(FakeRobot):

        def move_to_pose(self, pose):

            # Call the original FakeRobot movement method
            result = super().move_to_pose(pose)

            # Activate emergency stop after reaching approach pose
            if result and pose == approach_pose:
                self.emergency_stop_active = True

            return result

    # 3. Create robot and controller
    robot = EmergencyStopRobot()
    controller = PickPlaceController(robot)

    # 4. Execute the complete operation
    actual_operation = controller.execute_pick_and_place(
        fake_part_provider,
        approach_pose,
        pick_pose,
        place_pose,
        home_pose
    )

    # 5. Expected result
    expected_operation = False

    # 6. Check that the operation was aborted
    assert actual_operation is expected_operation

    # 7. Check that the robot stopped at the approach pose
    assert robot.current_pose == approach_pose

    # 8. Check that the gripper is not holding an object
    assert robot.is_gripper_holding() is False

    # 9. Check that emergency stop is active
    assert robot.is_emergency_stop_active() is True


# Test pick-and-place when no object is detected
def test_pick_and_place_no_part_detected():

    # 1. Create FakeRobot
    robot = FakeRobot()

    # 2. Create PickPlaceController
    controller = PickPlaceController(robot)

    # 3. Define example poses
    approach_pose = (200, -75, 70, 30)
    pick_pose = (200, -75, 20, 30)
    place_pose = (300, 50, 20, 0)
    home_pose = (0, 0, 100, 0)

    # 4. Execute the operation using a provider that returns None
    actual_operation = controller.execute_pick_and_place(
        no_part_provider,
        approach_pose,
        pick_pose,
        place_pose,
        home_pose
    )

    # 5. The operation should fail because no part was detected
    assert actual_operation is False

    # 6. The robot should not have moved
    assert robot.current_pose is None

    # 7. The gripper should not be holding anything
    assert robot.is_gripper_holding() is False


# Test pick-and-place when no object is detected
def test_pick_and_place_no_part_detected():

    # 1. Create FakeRobot
    robot = FakeRobot()

    # 2. Create PickPlaceController
    controller = PickPlaceController(robot)

    # 3. Define example poses
    approach_pose = (200, -75, 70, 30)
    pick_pose = (200, -75, 20, 30)
    place_pose = (300, 50, 20, 0)
    home_pose = (0, 0, 100, 0)

    # 4. Execute the operation using a provider that returns None
    actual_operation = controller.execute_pick_and_place(
        no_part_provider,
        approach_pose,
        pick_pose,
        place_pose,
        home_pose
    )

    # 5. The operation should fail because no part was detected
    assert actual_operation is False

    # 6. The robot should not have moved
    assert robot.current_pose is None

    # 7. The gripper should not be holding anything
    assert robot.is_gripper_holding() is False
