
# Generate the robot's pose for picking an object
def generate_pick_pose(robot_x, robot_y, pick_height, rotation_angle):
    
    pick_pose = (robot_x, robot_y, pick_height, rotation_angle)

    return pick_pose

# Generate the approach pose for the robot 
def generate_approach_pose(pick_pose, approach_offset):
    
    # Extract the required values from pick_pose
    robot_x = pick_pose[0]
    robot_y = pick_pose[1]
    pick_height = pick_pose[2]
    rotation_angle = pick_pose[3]

    # Calculate the approach height
    approach_height = pick_height + approach_offset

    approach_pose = (robot_x, robot_y, approach_height, rotation_angle)

    # Step 3: Return the approach pose
    return approach_pose

