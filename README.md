# Pick and Place Vision Robot

A Python-based pick-and-place simulation that detects rectangular
objects in an image, converts their pixel coordinates into robot
coordinates, generates pick and approach poses, and simulates robot
operations through a fake robot interface.

This hardware-free robotics assignment uses OpenCV for image processing,
NumPy for numerical and matrix operations, and pytest for automated
testing.

## 1. Project Overview

The system follows these main steps:

1.  Captures an image using a webcam, or loads a default sample image if
    webcam capture fails.
2.  Detects rectangular objects in the image using OpenCV.
3.  Calculates the centre coordinates and rotation angle of each
    detected object.
4.  Converts pixel coordinates into robot coordinates using calibration
    points.
5.  Generates pick and approach poses.
6.  Executes simulated pick-and-place operations using a fake robot.
7.  Checks gripper feedback, handles gripping retries, and responds to
    emergency-stop conditions.

## 2. Project Structure

``` text
pick_place_vision_robot/
├── images/
│   ├── test_objects.jpeg
│   ├── test_objects_annotated.png
│   ├── test_objects_main.jpeg
│   └── test_objects_main_annotated.png
├── src/
│   └── pick_place/
│       ├── __init__.py
│       ├── camera.py
│       ├── vision.py
│       ├── calibration.py
│       ├── poses.py
│       ├── robot_interface.py
│       ├── fake_robot.py
│       └── pick_place_controller.py
├── tests/
│   ├── test_vision.py
│   ├── test_calibration.py
│   ├── test_poses.py
│   ├── test_fake_robot.py
│   └── test_pick_place.py
├── main.py
├── test_camera.py
├── env_requirements.txt
├── pytest.ini
└── README.md
```

## 3. Project Architecture and Design Approach

My preferred approach to software development is to keep projects
modular, organized and easy to maintain.

I prefer assigning a separate responsibility to each Python module. For
example, camera operations are handled by `camera.py`, image processing
by `vision.py`, coordinate transformations by `calibration.py`, and
robot operations by their respective modules.

Within each module, I organized the implementation into individual
functions, with each function performing a specific task. Wherever
practical, I avoid placing large amounts of procedural code directly in
the main execution flow.

The `main.py` script acts as the central entry point, coordinating the
functions and modules to execute the complete workflow.

My objective is to keep the implementation simple, readable, and
maintainable, while making individual components easier to test, debug,
and modify independently.

## 4. Project Modules

  -----------------------------------------------------------------------
  Module                              Responsibility
  ----------------------------------- -----------------------------------
  `main.py`                           Main entry point that coordinates
                                      the complete pick-and-place
                                      workflow.

  `camera.py`                         Handles webcam capture, image
                                      loading, image resizing, and image
                                      display.

  `vision.py`                         Performs grayscale conversion,
                                      thresholding, contour detection,
                                      contour filtering, rectangular
                                      object detection, and image
                                      annotation.

  `calibration.py`                    Calculates the pixel-to-robot
                                      coordinate transformation using
                                      calibration points.

  `poses.py`                          Generates pick and approach poses
                                      using the calculated robot
                                      coordinates.

  `robot_interface.py`                Defines the abstract interface for
                                      robot operations.

  `fake_robot.py`                     Simulates robot movement, gripper
                                      operations, holding feedback, and
                                      emergency-stop behaviour.

  `pick_place_controller.py`          Coordinates the pick-and-place
                                      sequence, including part detection,
                                      movement, gripping, retries, and
                                      emergency-stop handling.

  `test_camera.py`                    Provides a standalone script for
                                      testing webcam capture.
  -----------------------------------------------------------------------

## 5. Technologies Used

-   Python
-   OpenCV
-   NumPy
-   Pytest
-   Git and GitHub

## 6. Installation

Clone the repository:

``` bash
git clone https://github.com/JcNavjot/pick-place-vision-robot.git
cd pick-place-vision-robot
```

Create a virtual environment:

``` bash
python3 -m venv .venv
```

Activate the environment:

``` bash
source .venv/bin/activate
```

Install the dependencies:

``` bash
pip install -r env_requirements.txt
```

## 7. Running the Project

Run the main program:

``` bash
python main.py
```

The program first attempts to capture an image from the webcam. If the
webcam cannot be opened or a frame cannot be captured, it loads the
default sample image instead.

The vision pipeline detects rectangular objects and saves an annotated
output image. The program then performs the coordinate transformation,
generates pick and approach poses, and executes the simulated
pick-and-place operations.

### Webcam capture controls

When running the project using the webcam, a live camera preview will appear.

SPACE: Capture the current webcam frame and pass it to the object-detection pipeline.

ESC: Cancel webcam capture and fall back to the default sample image.

The webcam is opened with up to three attempts if it cannot be accessed or a valid frame cannot be read. If all attempts fail, the application automatically loads the default sample image.

### Input options

The program supports two input modes:

-   **Default mode:** Attempts to capture an image from the webcam. If
    capture fails, the default sample image is loaded automatically.
-   **Custom image mode:** A user can provide an image path through the
    `--image` command-line argument. In this mode, the specified image
    is loaded directly without attempting webcam capture.

For example:

``` bash
# Try the webcam first, then fall back to the default image if needed
python main.py

# Load a specified image directly, without attempting webcam capture
python main.py --image images/test_objects.jpeg
```

I implemented this approach to make the program flexible. A user can
either use the webcam to detect rectangles or provide an image of their
choice.

To test webcam capture independently, run:

``` bash
python test_camera.py
```

**Note:** Press the `ESC` key to close the displayed image window.

## 8. Images and Detection Results

The following examples show the input images and the corresponding
outputs generated by the computer vision pipeline.

### Example 1: Object Detection

**Input Image**

[![Input image 1](images/test_objects.jpeg)](images/test_objects.jpeg)

**Object Detection and Annotation**

[![Annotated result
1](images/test_objects_annotated.png)](images/test_objects_annotated.png)

------------------------------------------------------------------------

### Example 2: Object Detection

**Input Image**

[![Input image
2](images/test_objects_main.jpeg)](images/test_objects_main.jpeg)

**Object Detection and Annotation**

[![Annotated result
2](images/test_objects_main_annotated.png)](images/test_objects_main_annotated.png)

------------------------------------------------------------------------

### Example 3 — Webcam Object Detection

The following example shows object detection using a frame captured directly from the webcam. The mobile phone is detected as a rectangular object; however, the bounding box also includes some surrounding background, demonstrating the current limitations of the detection pipeline.

![Example 3 - Webcam Object Detection](images/webcam_result.png)

[View full-size webcam detection result](images/webcam_result.png)

## 9. System Design

### Camera Module

The camera module supports webcam capture and image loading. It first
attempts to capture an image from the webcam. If the camera is
unavailable or frame capture fails, it loads the default sample image so
that the rest of the pipeline can continue.

### Vision Module

The vision module processes the input image using grayscale conversion,
thresholding, contour detection, and contour-area filtering.

OpenCV's minimum-area rotated bounding rectangle is used to estimate
each detected object's centre, dimensions, and orientation. Detected
objects are annotated on the image with their bounding rectangles and
centre points.

### Coordinate Calibration

Four calibration correspondences are used to map image pixel coordinates
into robot coordinates. The transformation coefficients are calculated
using least-squares estimation.

The camera resolution is 640 × 480 pixels, and robot coordinates are
expressed in millimetres.

### Pose Generation

Each detected object's pixel centre is converted into robot coordinates.

A pick pose is generated at a height of 20 mm. An approach pose is
generated 50 mm above the pick pose, retaining the same horizontal
position and orientation.

### Robot Interface and Simulation

A robot interface defines the operations required by the pick-and-place
controller.

A fake robot implementation simulates movement, gripper operations,
holding feedback, and emergency-stop conditions. This allows the control
logic to be tested without physical hardware.

### Pick-and-Place Controller

The controller manages the pick-and-place sequence:

1.  Waits for an available part.
2.  Moves to the approach pose.
3.  Descends to the pick pose.
4.  Closes the gripper and checks feedback.
5.  Retries gripping up to two additional times if necessary.
6.  Moves to the place pose.
7.  Opens the gripper.
8.  Returns to the home pose.

If gripping fails after all attempts, the current object is skipped and
an alarm is raised. Emergency-stop conditions interrupt the simulated
operation.

## 10. Automated Testing

The project uses pytest to verify the behaviour of individual components
and the pick-and-place control logic.

The `tests/` directory contains the following test modules:

  -----------------------------------------------------------------------
  Test module                         What it tests
  ----------------------------------- -----------------------------------
  `test_vision.py`                    Contour filtering and rectangular
                                      object detection.

  `test_calibration.py`               Pixel-to-robot coordinate
                                      transformation.

  `test_poses.py`                     Pick and approach pose generation.

  `test_fake_robot.py`                Simulated robot operations and
                                      state handling.

  `test_pick_place.py`                Pick-and-place execution, gripping
                                      retries, missing parts, and
                                      emergency-stop handling.
  -----------------------------------------------------------------------

Run the complete test suite from the project root:

``` bash
pytest -v
```

## 11. Error Handling and Limitations

The camera module handles unavailable cameras and unsuccessful frame
capture by falling back to the default sample image.

1. The vision pipeline uses thresholding and contour-area filtering.
Detection performance depends on factors such as lighting, image
background, object contrast, and camera positioning. During test, I found that the darker objects
against a light background generally provide better contrast for this
approach.

2. The current detection approach works with the prepared sample images, but its parameters may need further tuning for different images and environments. For example, during webcam testing, a rectangular mobile phone held in front of the camera(please refer to Example 3 — Webcam Object Detection) was not detected correctly. This can happen due to factors such as lighting, object contrast, background interference, and incorrect parameters in the vision script. 

3. The robot implementation is simulated in this project. However, the program is designed in such a way that it allows the simulated robot implementation to be replaced with a real robot implementation. For the real robot integration though, more configuration will be required. For example, hardware-specific communication, motion planning, calibration,
and appropriate safety mechanisms.

4. The current fake robot implementation simulates successful object release reliably. It does not yet simulate a failure scenario in which the gripper opens but the object remains stuck. In a real robot implementation, additional feedback or sensing would be required to verify successful object release and handle such failures.

5. For one of the objects in test_objects.png image, one rectangular object is being detected as 2 objects(please refer to Example 1 — Webcam Object Detection). This means the algorithm is detecting the rectangles properly but needs more tuning for little bit complicated objects.

### Potential Future Improvements

Further improvements could include proper hardware adjustment, tuning the contour-area thresholds using different camera images and object sizes, improving background rejection, and introducing additional filtering based on object dimensions and aspect ratios. Below are these points in details:

HARDWARE ADJUSTMENT:

1. For proper detection of images, I will first try to provide better lightning conditions so that objects are properly visible.

2. I will Keep the camera stable and perpendicular to the working surface. This can also affect the way objects are detected.

3. I will ensure objects are fully visible and not partially covered by hands or other objects.

SOFTWARE ADJUSTMENT:

2. I will experiment with different threshold types such as Fixed, Otsu and adpative. I think image detection will improve significantly after that.

3. I will tune the area values in contour filtering function. For example, I will choose different values for minimum area and maximum area and test with each of them. This will help in removing unnecessary noise and improved rectangular object detection.

4. I might also Explore trained object-detection models such as YOLO if traditional contour-based techniques cannot reliably distinguish target objects from background objects.

5. I will try to Ignore contours touching the image boundaries where they are likely to represent background regions. This will help segregate the rectangular objects better.

These improvements would help reduce false detections while maintaining the detection of actual rectangular objects. More advanced approaches could also be explored to improve detection reliability under different lighting and background conditions. I will refer to documentation and understand appropriate functions before further experimentation.

## 12. Assignment Questions

### 1. What edge cases did you consider? How would you integrate this with a real robot?

The implementation handles camera unavailability, unsuccessful image
capture, missing objects, unsuccessful gripping, retry limits, and
emergency-stop conditions.

For real robot integration, we will have to replace fake robot with a hardware-specific implementation of the particular robot's interface. The controller could then communicate with the actual robot and receive
gripper feedback. Additional validation of calibration, motion limits,
collision avoidance, and safety mechanisms would also be required.

I considered the following edge cases:

1.  **Camera unavailability:** If the webcam cannot be opened, the
    capture function reports the failure and releases the camera
    resource.
2.  **Unsuccessful image capture:** If a frame cannot be captured from
    the webcam, the program falls back to the provided default image.
3.  **Unsuccessful gripping:** If the gripper cannot hold the object, it
    makes two additional attempts. If all three attempts fail, an alarm
    will be raised.
4.  **Emergency stop:** The simulated robot checks the emergency-stop
    condition during its operations. If the emergency stop is activated,
    the operation is interrupted.

### 2. If the robot consistently picks an object 2 mm away from the expected position, where would you look first?

If the robot consistently picks an object with a positional deviation, I
would perform a sequence of checks to identify the issue. I would start
by checking the software and then investigate the hardware in a
systematic manner.

1.  **Camera-to-robot calibration:** I would first investigate the
    camera-to-robot calibration correspondences. I would also check the
    transformation coefficients to evaluate whether the coefficients in
    the affine transformation equations are being calculated correctly.
2.  **Coordinate transformations:** Next, I would check whether the
    coordinate transformations are correct. I would verify the
    coordinate frames and axis directions to rule out any discrepancies.
3.  **Physical parameters:** If the calibration is correct, I would
    investigate other parameters such as camera mounting,
    tool-centre-point calibration, mechanical tolerances, and the
    accuracy of the detected object centre.

### 3. What should the software do when the emergency stop is released?

If the emergency stop is released, the robot should not automatically restart the robot or any pending pick and place operation. Instead the robot should follow SOP(Standard operating procedures) to resume it's operation in a safe manner. The software should remain in a safe stopped state until all safety checks are completed and an explicit restart commands is provided. If the robot stopped in midst of an operation, then the interrupted operation should be reassessed, this will help use decide whether the interrupted process should begin from the start or resume from where it was interrupted.

## 13. Use of AI Tools

LLM-based tools were used as development assistants to support code
refinement, test development, debugging, and documentation.

Suggested changes were reviewed and tested during development.
