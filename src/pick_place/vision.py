# Import libraries

import cv2
import numpy as np
from .camera import load_image, preprocess_image, display_image

# --------- Function definitions ---------
# convert image to gray-scale.
def convert_to_grayscale(image):

    ## Greyscale conversion for further image processing
    grayscale_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # shape
    print(grayscale_image.shape)

    return grayscale_image

# Define threshold function
def apply_threshold(image):

    # Blur slightly to reduce noise, then use Otsu to find the optimal threshold
    blurred_img = cv2.GaussianBlur(image, (5, 5), 0)
    ret, thresholded_img = cv2.threshold(blurred_img, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    return thresholded_img

# Detect contours for the image
def detect_contours(binary_image):
    
    contours, hierarchy = cv2.findContours(binary_image, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    return contours, hierarchy

# Draw detected contours on a copy of the original image.
def draw_contours(image, contours):
   
    contour_image = image.copy()

    cv2.drawContours(
        contour_image,
        contours,
        -1,
        (0, 255, 0),
        2
    )

    return contour_image

# Filter countours according to area for filtering..
def filter_contours(contours, min_area, max_area):

    filtered_contours = []

    for contour in contours:

        # 1. Calculate the contour area
        contour_area = cv2.contourArea(contour, oriented=False)
       
        # 2. Check whether the area is within the specified range
        if min_area < contour_area < max_area:

            filtered_contours.append(contour)

    #print("Original number of contours:", len(contours))
    print("Filtered number of contours:", len(filtered_contours))

    return filtered_contours

# Optional: Function to visually get or inspect contour areas: choose suitable filtering thresholds
def compute_contour_areas(contours):

    contour_areas = []

    for contour in contours:

        # Calculate contour area
        contour_area = cv2.contourArea(contour, oriented=False)

        # Store area in the list
        contour_areas.append(contour_area)


    # Sort areas in descending order
    sorted_contour_areas = sorted(contour_areas, reverse=True)

    return sorted_contour_areas

# Draw filtered contours on image
def draw_filtered_contours(image, filtered_contours):

    # Make a copy of the original image
    output_image = image.copy()


    # Draw filtered contours on the copy
    cv2.drawContours(
            output_image,
            filtered_contours,
            -1,
            (0, 255, 0),
            2
        )
    
    return output_image


# Get the rectangle parameters ... 
def calculate_bounding_rectangles(filtered_contours):

    bounding_rectangles = []

    for contour in filtered_contours:

        # 1. Calculate minimum-area rotated rectangle
        center, dimensions, angle = cv2.minAreaRect(contour)

        # 2. Store the rectangle information
        bounding_rectangles.append((center, dimensions, angle))

    return bounding_rectangles

# Get detected Objects parameters.
def detect_objects(bounding_rectangles):

    detected_objects = []

    for center, dimensions, angle in bounding_rectangles:

        object_data = {
            "pixel_center": center,
            "rectangle_dimensions": dimensions,
            "rotation_angle": angle
        }

        detected_objects.append(object_data)

    # Display detected object information.
    print(f"Number of objects detected: {len(detected_objects)}")
    print("\n========== OBJECT PARAMETERS ==========")
    for index, obj in enumerate(detected_objects, start=1):

        print(f"\nObject {index}")
        print(f"Centre: {obj['pixel_center']} pixels")
        print(f"Dimensions: {obj['rectangle_dimensions']} pixels")
        print(f"Rotation angle: {obj['rotation_angle']} degrees")
        print("-" * 40)

    # If no objects are detected
    if not detected_objects:
        print("No rectangular objects detected.")
    
    return detected_objects

# Draw the rectangles on the objects in a given image...
def draw_bounding_rectangles(image, bounding_rectangles):

    # Make a copy of the original image
    output_image = image.copy()

    for center, dimensions, angle in bounding_rectangles:

        # 1. Convert rotated rectangle information into corner points
        box_points = cv2.boxPoints((center, dimensions, angle))

        # 2. Convert corner points into integer coordinates
        box_points = np.int32(box_points)

        # 3. Reshape box_points for contour array
        box_points = box_points.reshape((-1, 1, 2))

        # 4. Draw the rotated rectangle
        cv2.drawContours(output_image, [box_points], -1, (0, 0, 255), 3)

        # 5. Convert center to integer before using in circle function.
        center = tuple(np.int32(center))

        # 4. Draw a circle at the centre
        cv2.circle(output_image, center, 5, (0, 0, 255), -1)

    return output_image

# Draw rectangles around rectangular objects .
def detect_rectangles_on_image(image):
    
    # Step 1: If image exists.
    if image is None:
        print("Error: Cannot process an invalid image.")
        return None
    
    # Step 2: Resize the image.
    resized_image = preprocess_image(image)

    # Step 3: Convert to Grayscale
    grayscale_image = convert_to_grayscale(resized_image)

    # Step 4: Apply threshold
    thresholded_image = apply_threshold(grayscale_image)

    # Step 5: Detect Contours
    contours, hierarchy = detect_contours(thresholded_image)

    # Step 6: Filter Contours
    filtered_contours = filter_contours(contours, 2000, 300000)

    # Step 7: Compute Bounding rectangles
    bounding_rectangles = calculate_bounding_rectangles(filtered_contours)

    # Step 8: Extract object centres and rotation angles
    detected_objects = detect_objects(bounding_rectangles)
    
    # Step 9: Draw the rectangles
    image_with_rectangles = draw_bounding_rectangles(resized_image, bounding_rectangles)

    return detected_objects, image_with_rectangles

# Display the final image..
def run_vision_pipeline(image_path):

    # Load image
    image = load_image(image_path)

    # Detect objects and generate annotated image
    detected_objects, image_with_rectangles = detect_rectangles_on_image(image)

    # Save Annotated image
    save_annotated_image(image_with_rectangles, "images/annotated_result.png")
    
    # Display annotated image
    display_image("Detected rectangles", image_with_rectangles)

    return detected_objects

# Save the annotated image ..
def save_annotated_image(image, output_path):
    
    save_success = cv2.imwrite(output_path, image)

    if not save_success:
        raise IOError("Could not save annotated image.")

    print(f"Annotated image saved: {output_path}")

# Main function: -------- for function execution ---------
if __name__ == "__main__":

    # Get the final image with rectangles drawn on it
    detected_objects = run_vision_pipeline("images/test_objects.jpeg")
    
