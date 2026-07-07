import pyautogui
import time

class CursorClick:
    """Handle mouse cursor movement and clicking with hand gesture detection"""
    
    def __init__(self):
        self.clicked = False
        self.last_click_time = 0
        self.click_delay = 0.5  # Delay between clicks in seconds
        
    def calculate_distance(self, point1, point2):
        """Calculate distance between two points"""
        import math
        return math.sqrt((point1[0] - point2[0])**2 + (point1[1] - point2[1])**2)
    
    def move_cursor(self, x, y):
        """Move cursor to position (x, y)"""
        try:
            pyautogui.moveTo(x, y, duration=0.05)
        except Exception as e:
            print(f"Error moving cursor: {e}")
    
    def handle_click(self, landmarks, frame_width, frame_height):
        """
        Handle click detection based on distance between thumb and index finger
        
        Args:
            landmarks: List of hand landmarks from mediapipe
            frame_width: Width of the video frame
            frame_height: Height of the video frame
        """
        if not landmarks or len(landmarks) < 9:
            return 0
        
        # Get thumb and index finger positions
        # Landmark 4 = thumb tip, Landmark 8 = index finger tip
        thumb = landmarks[4]
        index_finger = landmarks[8]
        
        # Convert to pixel coordinates
        thumb_x, thumb_y = int(thumb[1]), int(thumb[2])
        index_x, index_y = int(index_finger[1]), int(index_finger[2])
        
        # Calculate distance between thumb and index finger
        distance = self.calculate_distance((thumb_x, thumb_y), (index_x, index_y))
        
        current_time = time.time()
        
        # Click if distance is small (fingers close together)
        if distance < 20 and not self.clicked:
            if current_time - self.last_click_time > self.click_delay:
                try:
                    pyautogui.click()
                    print(f"Click! Distance: {distance:.2f}")
                    self.clicked = True
                    self.last_click_time = current_time
                except Exception as e:
                    print(f"Error clicking: {e}")
        
        # Reset click when fingers are far apart
        if distance > 30:
            self.clicked = False
        
        return distance
    
    def handle_page_navigation(self, landmarks):
        """
        Navigate pages using finger click - using multiple methods for compatibility
        Close fingers together = Next Page
        
        Args:
            landmarks: List of hand landmarks from mediapipe
        """
        if not landmarks or len(landmarks) < 9:
            return 0
        
        # Get thumb and index finger positions
        thumb = landmarks[4]
        index_finger = landmarks[8]
        
        # Convert to pixel coordinates
        thumb_x, thumb_y = int(thumb[1]), int(thumb[2])
        index_x, index_y = int(index_finger[1]), int(index_finger[2])
        
        # Calculate distance between thumb and index finger
        distance = self.calculate_distance((thumb_x, thumb_y), (index_x, index_y))
        
        current_time = time.time()
        
        # Go to next page if distance is small (fingers close together)
        if distance < 20 and not self.clicked:
            if current_time - self.last_click_time > self.click_delay:
                try:
                    print(f"Navigating to NEXT PAGE! Distance: {distance:.2f}")
                    
                    # Method 1: Scroll down (works for most browsers/PDFs)
                    pyautogui.scroll(-5)  # Negative = scroll down
                    time.sleep(0.1)
                    
                    # Method 2: Page Down key
                    pyautogui.press('pagedown')
                    time.sleep(0.1)
                    
                    # Method 3: Space bar (works for presentations)
                    pyautogui.press('space')
                    time.sleep(0.1)
                    
                    # Method 4: End key
                    pyautogui.press('end')
                    
                    self.clicked = True
                    self.last_click_time = current_time
                    print(">>> PAGE NAVIGATION SENT - Multiple Methods <<<")
                    
                except Exception as e:
                    print(f"Error navigating page: {e}")
        
        # Reset click when fingers are far apart
        if distance > 30:
            self.clicked = False
        
        return distance
    
    def handle_previous_page(self, landmarks):
        """
        Navigate to previous page using specific gesture
        
        Args:
            landmarks: List of hand landmarks from mediapipe
        """
        if not landmarks or len(landmarks) < 9:
            return 0
        
        # Get thumb and index finger positions
        thumb = landmarks[4]
        index_finger = landmarks[8]
        
        # Convert to pixel coordinates
        thumb_x, thumb_y = int(thumb[1]), int(thumb[2])
        index_x, index_y = int(index_finger[1]), int(index_finger[2])
        
        # Calculate distance between thumb and index finger
        distance = self.calculate_distance((thumb_x, thumb_y), (index_x, index_y))
        
        current_time = time.time()
        
        # Go to previous page if distance is small
        if distance < 20 and not self.clicked:
            if current_time - self.last_click_time > self.click_delay:
                try:
                    print(f"Navigating to PREVIOUS PAGE! Distance: {distance:.2f}")
                    
                    # Method 1: Page Up key
                    pyautogui.press('pageup')
                    
                    # Method 2: Left Arrow (for some applications)
                    time.sleep(0.1)
                    pyautogui.press('left')
                    
                    self.clicked = True
                    self.last_click_time = current_time
                    print("Previous page navigation sent!")
                    
                except Exception as e:
                    print(f"Error navigating page: {e}")
        
        # Reset click when fingers are far apart
        if distance > 30:
            self.clicked = False
        
        return distance
    
    def click_once(self, delay_before=5, delay_after=0.3):
        """
        Simple click with delay before and after
        
        Args:
            delay_before: Wait time before clicking (seconds)
            delay_after: Wait time after clicking (seconds)
        """
        print(f"Waiting {delay_before} seconds before click...")
        time.sleep(delay_before)
        
        try:
            pyautogui.click()
            print("Clicked!")
        except Exception as e:
            print(f"Error clicking: {e}")
        
        time.sleep(delay_after)
