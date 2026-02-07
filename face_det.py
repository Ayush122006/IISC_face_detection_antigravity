"""
Face Detection Module

This module provides the core logic for detecting faces in an image frame.
It uses OpenCV's Haar Cascade classifier.
"""

from pathlib import Path
from typing import Tuple, List, Optional
import cv2
import numpy as np
import sys

# Constants for colors (BGR format)
GREEN: Tuple[int, int, int] = (0, 255, 0)
BLUE: Tuple[int, int, int] = (255, 0, 0)

# Face detection parameters
SCALE_FACTOR: float = 1.1
MIN_NEIGHBORS: int = 5
MIN_SIZE: Tuple[int, int] = (30, 30)

class FaceDetector:
    """
    A class to handle face detection using OpenCV Haar Cascades.
    """

    def __init__(self) -> None:
        """
        Initialize the FaceDetector by loading the Haar Cascade classifier.
        """
        self.classifier = self._setup_classifier()

    def _setup_classifier(self) -> cv2.CascadeClassifier:
        """
        Initializes and returns the Haar Cascade classifier.
        """
        # Try to use the data path from cv2
        try:
            cascade_path = Path(cv2.data.haarcascades) / "haarcascade_frontalface_default.xml"
            classifier = cv2.CascadeClassifier(str(cascade_path))
            
            if not classifier.empty():
                return classifier
                
        except AttributeError:
            pass # cv2.data might not be available in some versions
            
        # Fallback: try loading directly assuming standard install or local file
        cascade_path = "haarcascade_frontalface_default.xml"
        classifier = cv2.CascadeClassifier(cascade_path)
        
        if classifier.empty():
             # Last ditch effort: print a helpful error if we can't find it
             print(f"Error: Could not find 'haarcascade_frontalface_default.xml'.")
             print("Ensure opencv-python is installed correctly or place the xml file in the working directory.")
             # We rely on the failure in the next steps if this returns empty, 
             # but strictly we should raise an error.
             # However, giving a chance to run if the user fixes it is okay.
             raise RuntimeError("Failed to load Haar Cascade classifier.")
            
        return classifier

    def detect_faces(self, frame: np.ndarray) -> List[Tuple[int, int, int, int]]:
        """
        Detects faces in the given frame.

        Args:
            frame: The input image frame (BGR).

        Returns:
            A list of tuples (x, y, w, h) representing the bounding boxes of detected faces.
        """
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.classifier.detectMultiScale(
            gray,
            scaleFactor=SCALE_FACTOR,
            minNeighbors=MIN_NEIGHBORS,
            minSize=MIN_SIZE
        )
        if len(faces) == 0:
            return []
        return faces

    def draw_detections(self, frame: np.ndarray, faces: List[Tuple[int, int, int, int]]) -> np.ndarray:
        """
        Draws bounding boxes and face count on the frame.

        Args:
            frame: The input image frame.
            faces: List of detected face bounding boxes.

        Returns:
            The frame with annotations.
        """
        # Draw bounding boxes
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), BLUE, 2)

        # Display the number of faces in the top right corner
        num_faces = len(faces)
        height, width, _ = frame.shape
        text = f"Faces: {num_faces}"
        
        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = 1
        thickness = 2
        (text_width, text_height), _ = cv2.getTextSize(text, font, font_scale, thickness)
        
        text_x = width - text_width - 10
        text_y = text_height + 10

        cv2.putText(
            frame,
            text,
            (text_x, text_y),
            font,
            font_scale,
            GREEN,
            thickness,
            cv2.LINE_AA
        )
        return frame

# FaceDetectionApp class and main block removed for refactoring into UI application.
