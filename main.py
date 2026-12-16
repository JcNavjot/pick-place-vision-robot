# Import camera functions
from src.pick_place.camera import load_image, display_image, get_camera_image

# Import vision functions
from src.pick_place.vision import detect_rectangles_on_image, save_annotated_image

# Import calibration functions
from src.pick_place.calibration import (
    build_calibration_matrix,
    calculate_transformation_coefficients,
    pixel_to_robot_coordinates
)

# Import pose generation functions
from src.pick_place.poses import (
    generate_pick_pose,
    generate_approach_pose
)

# Import robot classes
from src.pick_place.fake_robot import FakeRobot
from src.pick_place.pick_place_controller import PickPlaceController

# Others
import argparse

# Function to provide executing the script(with providing argument) with default image instead of a web cam
def parse_arguments():

    # Create argument parser
    parser = argparse.ArgumentParser(
        description="Pick and Place Vision Robot"
    )

    # Add optional image argument
    parser.add_argument(
        "--image",
        type=str,
        help="Path to image file. Skips webcam capture."
    )

    # Parse command-line arguments
    args = parser.parse_args()

    return args


# ----------- Main application function ---------------
def main():

    # ---------- Input Image Processing -----------
    # Step 1: Load image
    # Load image from webcam. If not available, then load the default one.
    
    # Parse command-line arguments
    args = parse_arguments()

    # Load image based on input method
    if args.image:
        image = load_image(args.image)
    else:
        image = get_camera_image("images/test_objects_main.jpeg")
     
    # ------------ Vision Operations ---------------
    # Step 2: Detect objects
    detected_objects, image_with_rectangles = detect_rectangles_on_image(image)

    # Save the Image
    save_annotated_image(image_with_rectangles, "images/annotated_result.png")
    
    # Step 3: Validate detection results
    if detected_objects is None:
        print("Error: Image processing failed.")
        return

    if not detected_objects:
        print("No objects available for pick-and-place.")
        return

    # ---------- Calibration parameters ---------------
    # Step 4: Define pixel calibration points
    pixel_calibration_points = [
        (100, 100),
        (540, 100),
        (540, 380),
        (100, 380)
    ]

    # Step 5: Define corresponding robot coordinates (mm)
    robot_calibration_points = [
        (150, -150),
        (150, 70),
        (290, 70),
        (290, -150)
    ]

    # Step 6: Build calibration matrix
    calibration_matrix = build_calibration_matrix(pixel_calibration_points)

    # Step 7: Calculate transformation coefficients
    theta_x, theta_y = calculate_transformation_coefficients(calibration_matrix, robot_calibration_points)

    # Step 8: Convert detected pixel coordinates to robot coordinates
    robot_coordinates = []   # X, Y, THETA

    for detected_object in detected_objects:

        pixel_center = detected_object["pixel_center"]
        rotation_angle = detected_object["rotation_angle"]

        # Convert pixel coordinates to robot coordinates
        robot_x, robot_y = pixel_to_robot_coordinates(pixel_center, theta_x, theta_y)

        # Store robot coordinates and rotation angle
        robot_object = {
            "robot_x": robot_x,
            "robot_y": robot_y,
            "rotation_angle": rotation_angle
        }

        robot_coordinates.append(robot_object)

    # Display converted robot coordinates
    print("\n========== ROBOT COORDINATES ==========")

    for index, robot_object in enumerate(robot_coordinates, start=1):

        print(f"\nObject {index}")
        print(f"Robot X: {robot_object['robot_x']:.2f} mm")
        print(f"Robot Y: {robot_object['robot_y']:.2f} mm")
        print(f"Rotation: {robot_object['rotation_angle']:.2f} degrees")
        print("-" * 40)

    # ----------- Generate Poses ------------
    # Step 9: Generate pick and approach poses
    pick_height = 20 
    approach_offset = 50  

    generated_poses = [] # Collection of pick and approach poses

    for robot_object in robot_coordinates:

        robot_x = robot_object["robot_x"]
        robot_y = robot_object["robot_y"]
        rotation_angle = robot_object["rotation_angle"]

        # Generate pick pose
        pick_pose = generate_pick_pose(robot_x, robot_y, pick_height, rotation_angle)

        # Generate approach pose
        approach_pose = generate_approach_pose(pick_pose, approach_offset)

        # Store both poses
        object_poses = {
            "pick_pose": pick_pose,
            "approach_pose": approach_pose
        }

        generated_poses.append(object_poses)

    # --------- Execute Robot Controller ------------
    # Step 10: Initialise fake robot and controller

    robot = FakeRobot()
    controller = PickPlaceController(robot)

    # Define place and home poses(Assumptions .)
    place_pose = (300, 50, 20, 0)
    home_pose = (0, 0, 100, 0)
    
    # Step 11: Execute pick-and-place for each detected object
    for index, object_poses in enumerate(generated_poses):

        print(f"\n========== PICK AND PLACE: OBJECT {index + 1} ==========")

        pick_pose = object_poses["pick_pose"]
        approach_pose = object_poses["approach_pose"]

        # Provide the already-detected object to the controller
        detected_object = detected_objects[index]

        def part_provider():
            return detected_object

        # Execute the complete pick-and-place cycle
        success = controller.execute_pick_and_place(
            part_provider,
            approach_pose,
            pick_pose,
            place_pose,
            home_pose
        )

        if success:
            print(f"Object {index + 1}: Pick-and-place successful.")
        else:
            print(f"Object {index + 1}: Pick-and-place failed.")

    # --------- Output Image processing -----------
    
    # Display the annotated image
    display_image("Detected rectangles: ", image_with_rectangles)


# ---------- Main Function Execution -------------
if __name__ == "__main__":
    main()