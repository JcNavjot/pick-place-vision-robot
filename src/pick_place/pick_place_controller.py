# Import necessary libraries

import time

# Implement pick place controller class
class PickPlaceController:

    def __init__(self, robot):

        self.robot = robot
        self.emergency_stop_active = False

    # Receive pose data for the movement of the robot
    def wait_for_part(self, part_provider, timeout=5.0, poll_interval=0.1):

        # Record the starting time using time.monotonic()
        start_time = time.monotonic()
    
        # Continue checking while the timeout has not expired:
        while time.monotonic() - start_time < timeout:

            if self.robot.is_emergency_stop_active():
                print("Emergency stop activated. Aborting.")
                return None
    
            # Ask part_provider for an available part
            detected_part = part_provider()

            if detected_part is not None:
                return detected_part

            # introduce time delay before checking again incase the data isn't available.
            time.sleep(poll_interval)
    
        # If timeout expires, return none
        return None


    # Move the robot to pick pose 
    def move_to_pick_pose(self, approach_pose, pick_pose):

        # Approach pose
        # Check whether emergency stop is active
        if self.robot.is_emergency_stop_active():
            return False

        # Move robot to approach pose
        move_approach_pose = self.robot.move_to_pose(approach_pose)

        # Check whether movement was successful
        if not move_approach_pose:
            return False

        # Pick pose
        # Check whether emergency stop is active again
        if self.robot.is_emergency_stop_active():
            return False

        # Move robot to pick pose
        move_pick_pose = self.robot.move_to_pose(pick_pose)

        # Check whether movement was successful
        if not move_pick_pose:
            return False
       
        return True

    # Function to check whether the object was gripped within 3 attempts
    def grip_object(self):

        # Check whether emergency stop is active
        if self.robot.is_emergency_stop_active():
            return False

        gripper_feedback = False

        # Start a loop allowing three gripping attempts
        for attempt in range(3):

            # Check whether emergency stop is active again 
            if self.robot.is_emergency_stop_active():
                return False
            
            # ------ Attempt to close the gripper --------
            close_gripper = self.robot.close_gripper()

            # Check whether the gripper command succeeded, if not then jump to the next attempt(skip feedback and retry)
            if not close_gripper:
                continue
                
            # ------ Check gripper feedback --------
            gripper_feedback = self.robot.is_gripper_holding()

            # If the object is successfully held:
            if gripper_feedback:
                break
                    
        # If all three attempts fail:
        if not gripper_feedback:
            print("Raise the alarm")
            return False

        # If gripping succeeds:
        return gripper_feedback
    
    # Implement moving to approach and place poses.
    def lift_and_move_to_place(self, approach_pose, place_pose):

        # Check whether emergency stop is active
        if self.robot.is_emergency_stop_active():
            return False

        # Lift the object to approach pose
        move_approach = self.robot.move_to_pose(approach_pose)

        # Check whether lifting was successful
        if not move_approach:
            return False

        # Check emergency stop again
        if self.robot.is_emergency_stop_active():
            return False

        # Move the object to place pose
        move_place = self.robot.move_to_pose(place_pose)

        # Check whether movement was successful
        if not move_place:
            return False
            
        # Return True when both movements succeed
        return True


    # Release the object at the placement position
    def release_object(self):

        # 1. Check emergency stop
        if self.robot.is_emergency_stop_active():
            return False

        # 2. Open the gripper
        open_gripper = self.robot.open_gripper()

        # 3. Check whether the opening command succeeded
        if not open_gripper:
            return False

        # 4. Check emergency stop again
        if self.robot.is_emergency_stop_active():
            return False

        # 5. Check gripper feedback
        # The gripper should no longer be holding the object
        gripper_holding = self.robot.is_gripper_holding()

        # 6. Return success or failure
        return not gripper_holding
            

    # Return robot to its home position
    def return_home(self, home_pose):

        # 1. Check emergency stop
        if self.robot.is_emergency_stop_active():
            return False

        # 2. Move robot to home pose
        go_to_home = self.robot.move_to_pose(home_pose)

        # 3. Check whether movement succeeded
        if go_to_home:
            return True
        else:
            return False
 

    # Execute the complete pick-and-place sequence
    def execute_pick_and_place(self, part_provider, approach_pose, pick_pose,
        place_pose, home_pose):

        # 1. Wait for an available part
        detected_part = self.wait_for_part(part_provider)

        # If no part is detected within the timeout:
        if detected_part is None:
            return False

        # 2. Move to approach pose and then pick pose
        pick_sequence_success = self.move_to_pick_pose(approach_pose, pick_pose)

        # Stop the movement sequence if robot couldn't reach approach pose.
        if not pick_sequence_success:
            return False

        # 3. Grip the object
        grip_success = self.grip_object()

        # Stop the robot If object couldn't be gripped
        if not grip_success:
            return False

        # 4. Lift the object and move to placement position
        lift_success = self.lift_and_move_to_place(approach_pose, place_pose)

        # Stop robot movement if object wasn't picked up successfully.
        if not lift_success:
            return False
        
        # 5. Release the object
        release_success = self.release_object()

        # Stop movement if robot couldn't release the object successfully.
        if not release_success:
            return False

        # 6. Return robot to home position
        home_success = self.return_home(home_pose)

        # Stop robot movement if robot couldn't reach the home position successfully.
        if not home_success:
            return False    

        # 7. Return success
        return True



    
