import pyautogui
import time
import subprocess

class AdvancedNavigation:
    """Advanced page navigation with multiple methods and window management"""
    
    def __init__(self):
        self.last_navigation_time = 0
        self.navigation_delay = 0.5
        
    def click_at_position(self, x, y):
        """Click at specific position to ensure window focus"""
        try:
            pyautogui.click(x, y)
            time.sleep(0.1)
        except Exception as e:
            print(f"Error clicking: {e}")
    
    def next_page(self, cursor_x=None, cursor_y=None):
        """Navigate to next page using multiple methods"""
        current_time = time.time()
        
        if current_time - self.last_navigation_time < self.navigation_delay:
            return False
        
        try:
            # Click at cursor position to ensure focus (if cursor position provided)
            if cursor_x and cursor_y:
                self.click_at_position(cursor_x, cursor_y)
                time.sleep(0.1)
            
            # Method 1: Scroll wheel (universal for browsers)
            print("↓ Scrolling down...")
            pyautogui.scroll(-5)
            time.sleep(0.15)
            
            # Method 2: Space bar (presentations, some PDFs)
            print("→ Pressing Space...")
            pyautogui.press('space')
            time.sleep(0.15)
            
            # Method 3: Down arrow (some applications)
            print("↓ Pressing Down Arrow...")
            pyautogui.press('down')
            time.sleep(0.15)
            
            # Method 4: Page Down (PDFs, documents)
            print("⟲ Pressing Page Down...")
            pyautogui.press('pagedown')
            time.sleep(0.15)
            
            # Method 5: Right arrow (presentations)
            print("→ Pressing Right Arrow...")
            pyautogui.press('right')
            
            self.last_navigation_time = current_time
            print("\n✓ NEXT PAGE - Navigation Complete!\n")
            return True
            
        except Exception as e:
            print(f"Error in next_page: {e}")
            return False
    
    def previous_page(self, cursor_x=None, cursor_y=None):
        """Navigate to previous page using multiple methods"""
        current_time = time.time()
        
        if current_time - self.last_navigation_time < self.navigation_delay:
            return False
        
        try:
            # Click at cursor position to ensure focus
            if cursor_x and cursor_y:
                self.click_at_position(cursor_x, cursor_y)
                time.sleep(0.1)
            
            # Method 1: Scroll up
            print("↑ Scrolling up...")
            pyautogui.scroll(5)
            time.sleep(0.15)
            
            # Method 2: Shift+Space (reverse space)
            print("← Pressing Shift+Space...")
            pyautogui.hotkey('shift', 'space')
            time.sleep(0.15)
            
            # Method 3: Up arrow
            print("↑ Pressing Up Arrow...")
            pyautogui.press('up')
            time.sleep(0.15)
            
            # Method 4: Page Up
            print("⟲ Pressing Page Up...")
            pyautogui.press('pageup')
            time.sleep(0.15)
            
            # Method 5: Left arrow
            print("← Pressing Left Arrow...")
            pyautogui.press('left')
            
            self.last_navigation_time = current_time
            print("\n✓ PREVIOUS PAGE - Navigation Complete!\n")
            return True
            
        except Exception as e:
            print(f"Error in previous_page: {e}")
            return False
    
    def single_scroll(self):
        """Perform a single smooth scroll down"""
        try:
            pyautogui.scroll(-3)
            self.last_navigation_time = time.time()
            return True
        except Exception as e:
            print(f"Error scrolling: {e}")
            return False
    
    def double_scroll(self):
        """Perform double scroll for larger page movements"""
        try:
            pyautogui.scroll(-5)
            time.sleep(0.2)
            pyautogui.scroll(-5)
            self.last_navigation_time = time.time()
            return True
        except Exception as e:
            print(f"Error in double scroll: {e}")
            return False
