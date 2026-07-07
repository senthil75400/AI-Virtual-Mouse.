import cv2
import pyautogui


import math


class MouseController:

    def __init__(self):

        self.screen_width, self.screen_height = pyautogui.size()

    def control_mouse(self, landmarks, frame):

        h, w, _ = frame.shape

        index = landmarks[8]

        thumb = landmarks[4]

        x = index[1]
        y = index[2]

        screen_x = self.screen_width / w * x
        screen_y = self.screen_height / h * y

        pyautogui.moveTo(screen_x, screen_y)

        distance = math.hypot(
            thumb[1] - index[1],
            thumb[2] - index[2]
        )

        if distance < 40:

            pyautogui.click()

            cv2.putText(
                frame,
                "CLICK",
                (30,60),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,0),
                2
            )
