
# import necessary libraries

import numpy as np
import pytest
from src.pick_place.calibration import (build_calibration_matrix, calculate_transformation_coefficients,
    pixel_to_robot_coordinates)


# Test matrix function...
def test_build_calibration_matrix():

    # Define the four pixel calibration points
    pixel_points = [
            (100, 100),
            (540, 100),
            (540, 380),
            (100, 380)
        ]

    # Actual Matrix from our function
    actual_matrix = build_calibration_matrix(pixel_points)

    # Expected matrix
    expected_matrix = np.array([
        [100, 100, 1],
        [540, 100, 1],
        [540, 380, 1],
        [100, 380, 1]
    ])

    # Compare the actual matrix with the expected matrix
    np.testing.assert_allclose(actual_matrix, expected_matrix)

# Function to check computed coefficients
def test_calculate_transformation_coefficients():

    # Define the four pixel calibration points
    pixel_points = [
            (100, 100),
            (540, 100),
            (540, 380),
            (100, 380)
        ]

    robot_points = [
        (150, -150),
        (150, 70),
        (290, 70),
        (290, -150)
        ]

    # Actual Matrix from our function
    actual_matrix = build_calibration_matrix(pixel_points)

    # Actual Coefficients
    actual_theta_x, actual_theta_y = calculate_transformation_coefficients(actual_matrix, robot_points)

    # Expected Coefficients
    expected_theta_x = np.array([0.0, 0.5, 100.0])
    expected_theta_y = np.array([0.5, 0.0, -200.0])

    # Compare actual and expected values .. 
    np.testing.assert_allclose(actual_theta_x, expected_theta_x, atol=1e-9)
    np.testing.assert_allclose(actual_theta_y, expected_theta_y, atol=1e-9)


# Test the obtained pixel to robot coordinates against actual coordinates
def test_pixel_to_robot_coordinates():

    # Define the four pixel calibration points
    pixel_points = [
        (100, 100),
        (540, 100),
        (540, 380),
        (100, 380)
    ]

    # Corresponding robot coordinates
    robot_points = [
        (150, -150),
        (150, 70),
        (290, 70),
        (290, -150)
        ]

    # Build the calibration matrix
    actual_matrix = build_calibration_matrix(pixel_points)

    # Compute Transformation coefficients
    actual_theta_x, actual_theta_y = calculate_transformation_coefficients(actual_matrix, robot_points)

    # NEW pixel coordinates for testing
    u,v = 250,200

    # Convert the pixel coordinate into robot coordinates
    actual_robot_x, actual_robot_y = pixel_to_robot_coordinates((u, v), actual_theta_x, actual_theta_y)

    # Expected robot coordinates
    expected_robot_x = 200.0
    expected_robot_y = -75.0

    # Compare calculated and expected coordinates
    assert actual_robot_x == pytest.approx(expected_robot_x)
    assert actual_robot_y == pytest.approx(expected_robot_y)
