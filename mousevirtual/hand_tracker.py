import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import urllib.request
import os

class HandTracker:

    def __init__(self):
        # Download the model if it doesn't exist
        model_path = 'hand_landmarker.task'
        if not os.path.exists(model_path):
            print("Downloading hand landmark model...")
            urllib.request.urlretrieve(
                'https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task',
                model_path
            )
            print("Model downloaded successfully!")
        
        # Create hand landmarker
        base_options = python.BaseOptions(model_asset_path=model_path)
        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            num_hands=1,
            min_hand_detection_confidence=0.7,
            min_hand_presence_confidence=0.7,
            min_tracking_confidence=0.7
        )
        self.hands = vision.HandLandmarker.create_from_options(options)
        self.draw = vision.drawing_utils

    def find_hands(self, frame):
        h, w, c = frame.shape
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Convert to mediapipe Image format
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        
        # Detect hand landmarks
        results = self.hands.detect(mp_image)

        landmark_list = []

        if results.hand_landmarks:
            for hand_landmarks in results.hand_landmarks:
                # Draw landmarks on frame
                self.draw.draw_landmarks(frame, hand_landmarks)
                
                # hand_landmarks is a list of landmarks
                for id, landmark in enumerate(hand_landmarks):
                    cx = int(landmark.x * w)
                    cy = int(landmark.y * h)
                    landmark_list.append((id, cx, cy))

        return frame, landmark_list