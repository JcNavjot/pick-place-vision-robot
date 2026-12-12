# Import libraries

import cv2
import numpy as np

## check whether image has been loaded succesfully. If yes, then continue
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
           
def preprocess_image(image, width=640, height=480):

    # Resize the image to width by height pixels
    resized_img = cv2.resize(image, (width, height))

    print("Resized image dimensions:", resized_img.shape)

    return resized_img


def display_image(window_name, image):

    cv2.imshow(window_name, image)
    
    while True:
        key = cv2.waitKey(1)

        if key == 27:  # ESC key
            break

    # shut the window if esc key is pressed.
    cv2.destroyAllWindows()


if __name__ == "__main__":

    ## calling load_image function ...
    image = load_image("images/test_objects.jpeg")

    if image is not None:

        resized_image = preprocess_image(image)

        print("Original dimensions:", image.shape)
        print("Resized dimensions:", resized_image.shape)

        display_image("Resized Image", resized_image)





















































