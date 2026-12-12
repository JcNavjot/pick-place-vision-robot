# Import necessary libraries ..
import numpy as np

# Define Functions.
# Create the Calibration Matrix

def build_calibration_matrix(pixel_points):

    # Convert pixel_points into a NumPy array(Numpy is used for matrix operations)
    pixel_points = np.array(pixel_points)

    # Extract the u coordinates
    u = pixel_points[:,0]

    # Extract the v coordinates
    v = pixel_points[:,1]

    # Create an array of ones with the same number of points
    ones = np.ones(len(pixel_points))

    # Combine u, v and ones into the calibration matrix
    matrix = np.column_stack((u, v, ones))

    return matrix

# Calculate transformation coefficients for robot X and Y.
def calculate_transformation_coefficients(calibration_matrix, robot_points):
    
    # Convert robot_points into a NumPy array
    robot_points = np.array(robot_points)

    # Extract robot X coordinates
    robot_x = robot_points[:,0]

    # Extract robot Y coordinates
    robot_y = robot_points[:,1]

    # Calculate coefficients for X
    coefficients_x = np.linalg.lstsq(calibration_matrix, robot_x, rcond=None)

    # Calculate coefficients for Y
    coefficients_y = np.linalg.lstsq(calibration_matrix, robot_y, rcond=None)

    # Return both coefficient arrays
    return coefficients_x[0], coefficients_y[0]


# Convert any provided pixels to corresponding robot coordinates
def pixel_to_robot_coordinates(pixel_point, theta_x, theta_y):

    # Step 1: Extract u and v from pixel_point
    u = pixel_point[0]
    v = pixel_point[1]

    # Step 2: Create an array containing u, v and 1
    pixel_vector = np.array([u,v,1])

    # Step 3: Calculate robot X using np.dot()
    robot_X = np.dot(pixel_vector, theta_x)

    # Step 4: Calculate robot Y using np.dot()
    robot_Y = np.dot(pixel_vector, theta_y)

    # Step 5: Return X and Y
    return robot_X, robot_Y


# Perform function execution
if __name__ == "__main__":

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

    A = build_calibration_matrix(pixel_points)

    print(A)
    #print("Matrix shape:", A.shape)

    theta_x, theta_y = calculate_transformation_coefficients(A, robot_points)

    #print("X coefficients:", theta_x)
    #print("Y coefficients:", theta_y)

    robot_x, robot_y = pixel_to_robot_coordinates((250, 200), theta_x, theta_y)

    #print("Robot X:", robot_x)
    #print("Robot Y:", robot_y)
