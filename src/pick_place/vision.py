# Import libraries

import cv2
import numpy as np
from camera import load_image, preprocess_image, display_image


# convert to gray-scale.
def convert_to_grayscale(image):

    ## Greyscale conversion for further image processing
    gray_img = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # shape
    print(gray_img.shape)

    return gray_img


# Define threshold function
def apply_threshold(image):

    ret, thresholded_img = cv2.threshold(image, 127, 255, cv2.THRESH_BINARY_INV)
    return thresholded_img

# Detect contours for the image
def detect_contours(binary_image):
    
    # Your implementation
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
    new_image = image.copy()


    # Draw filtered contours on the copy
    cv2.drawContours(
            new_image,
            filtered_contours,
            -1,
            (0, 255, 0),
            2
        )
    
    return new_image


# Get the rectangle parameters ... 
def calculate_bounding_rectangles(filtered_contours):

    bounding_rectangles = []

    for contour in filtered_contours:

        # 1. Calculate minimum-area rotated rectangle
        center, dimensions, angle = cv2.minAreaRect(contour)

        # Print the Parameters .
        print(f"Centre: X={center[0]:.2f}, Y={center[1]:.2f} pixels")
        print(f"Dimensions: Width={dimensions[0]:.2f}, Height={dimensions[1]:.2f} pixels")
        print(f"Rotation angle: {angle:.2f} degrees")
        print("-" * 40)

        # 2. Store the rectangle information
        bounding_rectangles.append((center, dimensions, angle))

    return bounding_rectangles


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

        # 5. Ccovert center to integer before using in circle function.
        center = tuple(np.int32(center))

        # 4. Draw a circle at the centre
        cv2.circle(output_image, center, 5, (0, 0, 255), -1)

    return output_image






# Main function: for function execution
if __name__ == "__main__":

    # Load the image
    image = load_image("images/test_objects.jpeg")
    
    if image is not None:
        resized_image = preprocess_image(image)
        gray_image = convert_to_grayscale(resized_image)
        thresholded_img = apply_threshold(gray_image)

        # ................ Calling functions ....................

        # Contour related functions ..
        contours, hierarchy = detect_contours(thresholded_img)
        
        # draw contours on resized image( the unfiltered contours).
        #contour_image = draw_contours(resized_image, contours)

        contour_areas = compute_contour_areas(contours)
        #print("Contour areas:", contour_areas)

        filtered_contours = filter_contours(contours, 3000, 300000)

        contour_image = draw_filtered_contours(resized_image, filtered_contours)

        bounding_rectangles = calculate_bounding_rectangles(filtered_contours)

        Rectangles_image = draw_bounding_rectangles(resized_image, bounding_rectangles)

        
        # .............display image after various operations ..............
        
        #display_image("Detected Contours", contour_image)

        #display_image("Grayed Image", gray_image)
        #display_image("Thresholded Image", thresholded_img)

        #display_image("Filtered Contours", contour_image)

        display_image("Rectangles: ", Rectangles_image)