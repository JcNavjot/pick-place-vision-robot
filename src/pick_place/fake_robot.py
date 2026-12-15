# importing RobotInterface class 
from src.pick_place.robot_interface import RobotInterface

# Define FakeRobot Class
class FakeRobot(RobotInterface):

    def __init__(self, grip_results=None):

        # Define initial state variables..
        self.current_pose = None
        self.gripper_holding = False
        self.emergency_stop_active = False

        # Create a copy of grip results provided by the user. If no grip results are provided, create an empty list instead
        self.grip_results = list(grip_results) if grip_results is not None else []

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

        # Check whether simulated grip outcomes are available
        if self.grip_results:

            # Get the next gripping outcome, one at a time ..
            grip_success = self.grip_results.pop(0)

        else:
            # Default to successful gripping
            grip_success = True

        # Update the gripper feedback state
        self.gripper_holding = grip_success

        # Return command status to show the close grip command was executed successfully.
        return True


    # Function to check if the gripper is holding the object or not
    def is_gripper_holding(self):

        return self.gripper_holding

    # Check whether the emergency stop is active or inactive.
    def is_emergency_stop_active(self):
        return self.emergency_stop_active