import os
import sys
import cv2
import pyautogui

# Ensure project directory is on sys.path so local modules can be resolved
proj_dir = os.path.abspath(os.path.dirname(__file__))
if proj_dir not in sys.path:
    sys.path.insert(0, proj_dir)

from hand_tracker import HandTracker
from mouse_controller import MouseController
from cursor_click import CursorClick
from advanced_navigation import AdvancedNavigation


def main():
    tracker = HandTracker()
    mouse = MouseController()
    cursor_click = CursorClick()
    nav = AdvancedNavigation()
    
    # Disable pyautogui failsafe (optional, for testing)
    pyautogui.FAILSAFE = False

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Unable to access the webcam.")
        return

    frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    
    print("=" * 50)
    print("Virtual Mouse System Started!")
    print("=" * 50)
    print("✓ Move your index finger to move cursor")
    print("✓ Bring thumb and index finger close together to go to NEXT PAGE")
    print("✓ Separate fingers wide apart to go to PREVIOUS PAGE")
    print("✓ Press ESC to exit")
    print("=" * 50)

    while True:
        success, frame = cap.read()
        if not success:
            break

        frame = cv2.flip(frame, 1)
        frame, landmarks = tracker.find_hands(frame)

        if landmarks:
            # Move cursor using index finger
            index_finger = landmarks[8]
            cursor_x = int(index_finger[1])
            cursor_y = int(index_finger[2])
            
            # Move the cursor
            cursor_click.move_cursor(cursor_x, cursor_y)
            
            # Handle page navigation (next page on finger click)
            distance = cursor_click.handle_page_navigation(landmarks)
            
            # If navigation was triggered, use advanced navigation
            if cursor_click.clicked and distance < 20:
                nav.next_page(cursor_x, cursor_y)
            
            # Display distance on frame for debugging
            cv2.putText(frame, f"Distance: {distance:.2f}", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
            if cursor_click.clicked:
                cv2.putText(frame, "NAVIGATING TO NEXT PAGE!", (10, 70), 
                           cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        cv2.imshow("Virtual Mouse - Finger Click for Page Navigation", frame)

        if cv2.waitKey(1) == 27:  # ESC key
            break

    cap.release()
    cv2.destroyAllWindows()
    print("=" * 50)
    print("Virtual Mouse System Stopped!")
    print("=" * 50)


if __name__ == "__main__":
    main()
