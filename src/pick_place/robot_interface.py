# Imports 

from abc import ABC, abstractmethod

# Define Robot Interface class .
class RobotInterface(ABC):

    @abstractmethod
    def move_to_pose(self, pose):
        # Move the robot to the specified pose.
        pass

    @abstractmethod
    def open_gripper(self):
        # Open the robot gripper.
        pass

    @abstractmethod
    def close_gripper(self):
        # Close the robot gripper.
        pass

    @abstractmethod
    def is_gripper_holding(self):
        # Check whether the gripper is holding an object.
        pass

    @abstractmethod
    def is_emergency_stop_active(self):
        # Check whether the emergency stop is active.
        pass
