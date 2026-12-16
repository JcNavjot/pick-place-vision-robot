# Import libraries

import cv2
import numpy as np
import time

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
def capture_from_webcam(max_retries=3, retry_delay=0.5, camera_index=0):

    for attempt in range(1, max_retries + 1):

        cap = cv2.VideoCapture(camera_index)

        try:
            if not cap.isOpened():
                print(f"Attempt {attempt}/{max_retries}: Could not open webcam.")

            else:
                print("Webcam opened. Press SPACE to capture or ESC to cancel.")

                while True:
                    ret, frame = cap.read()

                    if not ret or frame is None:
                        print("Could not read webcam frame.")
                        break

                    cv2.imshow("Live Webcam - Press SPACE to capture", frame)

                    key = cv2.waitKey(1) & 0xFF

                    # Press spacebar to capture the image
                    if key == ord(' '):
                        captured_image = frame.copy()
                        print("Image captured successfully!")
                        return captured_image

                    # Press esc to cancel the webcam capture action
                    elif key == 27:  # ESC key
                        print("Webcam capture cancelled.")
                        return None

        finally:
            cap.release()
            cv2.destroyAllWindows()

        if attempt < max_retries:
            print("Retrying webcam...")
            time.sleep(retry_delay)

    print("Webcam unavailable after all attempts.")
    return None


# Get Image from Camera 
def get_camera_image(image_path, max_retries=3):

    webcam_image = capture_from_webcam(max_retries=max_retries)

    if webcam_image is not None:
        return webcam_image

    print("Loading default sample image...")
    return load_image(image_path)



# ------------- Function Execution ------------
if __name__ == "__main__":

    ## calling load_image function ...
    image = load_image("images/test_objects.jpeg")

    if image is not None:

        resized_image = preprocess_image(image)

        print("Original dimensions:", image.shape)
        print("Resized dimensions:", resized_image.shape)

        display_image("Resized Image", resized_image)





















































