# import necessary libraries

import pytest
from src.pick_place.poses import (generate_pick_pose, generate_approach_pose)

# Test the generate pick pose function
def test_generate_pick_pose():

    # Define the input values
    robot_x = 200
    robot_y = -75
    pick_height = 20
    rotation_angle = 30

    # generate_pick_pose()
    generated_pose = generate_pick_pose(robot_x, robot_y, pick_height, rotation_angle)

    # Define the expected pose
    expected_pose = (200, -75, 20, 30)

    # Step 4: Compare actual and expected poses
    assert generated_pose == pytest.approx(expected_pose)

# Test the generate pose function
def test_generate_approach_pose():

    # Define the input values
    pick_pose = (200, -75, 20, 30)
    approach_offset = 50

    # Computed_Approach_pose
    approach_pose = generate_approach_pose(pick_pose, approach_offset)

    # Expected_Approach_pose
    expected_pose = (200,-75,70,30)

    # Compare actual and expected poses
    assert approach_pose == pytest.approx(expected_pose)


