from src.pick_place.camera import capture_from_webcam, display_image

# Capture image from webcam
frame = capture_from_webcam()

# Check if image was captured
if frame is not None:

    print("Webcam is working!")
    print("Image dimensions:", frame.shape)

    # Step 3: Display captured image
    display_image("Webcam Test", frame)

else:
    print("Webcam capture failed.")
