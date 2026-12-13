# importing RobotInterface class 
from src.pick_place.robot_interface import RobotInterface

# Define FakeRobot Class
class FakeRobot(RobotInterface):

    def __init__(self):

        # Define initial state variables..
        self.current_pose = None
        self.gripper_holding = False
        self.emergency_stop_active = False

    # Define moving to pose function.
    def move_to_pose(self, pose):

        # Don't execute any motion if emergency stop is active
        if self.emergency_stop_active:
            return False

        # Update the current pose of the robot.
        self.current_pose = pose
        return True

    # Open the Gripper
    def open_gripper(self):

        # Don't execute any motion if emergency stop is active
        if self.emergency_stop_active:
            return False

        # Update gripper state
        self.gripper_holding = False

        return True

    # Close the Gripper
    def close_gripper(self):

        # Don't execute any motion if emergency stop is active
        if self.emergency_stop_active:
            return False

        # Update gripper state
        self.gripper_holding = True

        return True

    # Function to check if the gripper is holding the object or not
    def is_gripper_holding(self):

        return self.gripper_holding

    # Check whether the emergency stop is active or inactive.
    def is_emergency_stop_active(self):
        return self.emergency_stop_active