# Import libraries

import cv2
import numpy as np

# ------- Function Definitions ---------
# check whether image has been loaded succesfully. If yes, then continue
def load_image(image_path):

    # Load image
    image = cv2.imread(image_path)
    
    if image is not None:
        
        print("Image loaded successfully!")
        print(type(image))

    else:
        
        #print("Image not loaded successfully.")
        raise FileNotFoundError(f"Could not load image")

    return image

# Preprocess the Image            
def preprocess_image(image, width=640, height=480):

    # Resize the image to width by height pixels
    resized_img = cv2.resize(image, (width, height))

    print("Resized image dimensions:", resized_img.shape)

    return resized_img

# Display the Image ..
def display_image(window_name, image):

    cv2.imshow(window_name, image)
    
    while True:
        key = cv2.waitKey(1)         # wait for key press 

        if key == 27:  # ESC key
            break

    # shut the window if esc key is pressed.
    cv2.destroyAllWindows()

# Get the Image from Webcam
def capture_from_webcam():

    # Step 1: Initialise webcam
    cap = cv2.VideoCapture(0)

    try:
        # Check if webcam opened successfully
        if not cap.isOpened():
            print("Could not open webcam.")
            return None

        ret, frame = cap.read()

        if not ret:
            print("Could not capture frame from webcam.")
            return None

        return frame

    finally:            # Release the camera irrespective of whether image was captured or not.
        cap.release()


# Get Image from Camera 
def get_camera_image(image_path):

    # Attempt webcam capture
    webcam_image = capture_from_webcam()

    # Check whether a valid frame was returned
    if webcam_image is not None:
        print("Webcam image captured successfully!")
        # If successful, use the webcam frame
        return webcam_image
    
    # Otherwise, print a fallback message
    print("Couldn't get image from webcam. Loading default image.")

    # Load the prepared image using load_image()
    image = load_image(image_path)

    # Step 6: Return the selected image
    return image


# ------------- Function Execution ------------
if __name__ == "__main__":

    ## calling load_image function ...
    image = load_image("images/test_objects.jpeg")

    if image is not None:

        resized_image = preprocess_image(image)

        print("Original dimensions:", image.shape)
        print("Resized dimensions:", resized_image.shape)

        display_image("Resized Image", resized_image)





















































