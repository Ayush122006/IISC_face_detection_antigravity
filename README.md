# Auto Face Capture System

A Python application that detects faces in real-time and provides auto-capture functionality with a GUI.

## Features
-   **Face Detection**: Real-time detection with bounding boxes.
-   **GUI**: half-screen window with Start/Pause controls.
-   **Manual Capture**: Button to save the current frame.
-   **Auto Capture**: Automatically saves a frame if a face is detected continuously for 5 seconds (with 5-second cooldown).
-   **Image Storage**: Saves images to `captured_images/` and `auto_captured_images/` with unique timestamps.

## Setup

1.  **Prerequisites**: Python 3.10+, Tkinter (usually included), OpenCV.

2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the main application:

```bash
python auto_face_capture.py
```

-   **Start/Pause**: Toggle the webcam feed.
-   **Capture**: Manually save a photo.
-   **Enable Auto Capture**: Check the box to start the auto-capture timer.
    -   Keep your face in the frame for **5 seconds** to trigger a capture.
    -   The system will wait **5 seconds** before capturing again.

## Files

-   `auto_face_capture.py`: Main entry point.
-   `ui.py`: Handles the user interface and capture logic.
-   `face_det.py`: Core face detection logic.
