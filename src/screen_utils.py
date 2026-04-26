import os
import sys
import cv2
import numpy as np
import contextlib
from PIL import ImageGrab
from typing import Tuple, Dict
import time

MONITOR_LEFT = {"width": 2560, "height": 1440, "scaling": 1.2}

UI_MAP_PCT = {
    "x_start": 0.556,
    "x_end": 0.925,
    "y_start": 0.7916,
    "y_end": 0.958
}

UI_VICTORY_COMP_PCT = {
    "x_start": 0.0,
    "x_end": 365.0/3440.0,
    "y_start": 280.0/1440.0,
    "y_end": 380.0/1440.0
}

def calculate_wayland_offset(monitor_config: Dict[str, float]) -> int:
    logical_width = monitor_config["width"] / monitor_config["scaling"]
    buffer_multiplier = 2 
    return int(logical_width * buffer_multiplier)

def calculate_regions(canvas_size: Tuple[int, int], left_monitor_config: Dict[str, float]) -> Dict[str, Tuple[int, int, int, int]]:
    canvas_width, canvas_height = canvas_size
    left_offset = calculate_wayland_offset(left_monitor_config)
    right_actual_width = canvas_width - left_offset

    map_x1 = left_offset + (right_actual_width * UI_MAP_PCT["x_start"])
    map_x2 = left_offset + (right_actual_width * UI_MAP_PCT["x_end"])
    map_y1 = canvas_height * UI_MAP_PCT["y_start"]
    map_y2 = canvas_height * UI_MAP_PCT["y_end"]
    
    result_x1 = left_offset + (right_actual_width * UI_VICTORY_COMP_PCT["x_start"])
    result_x2 = left_offset + (right_actual_width * UI_VICTORY_COMP_PCT["x_end"])
    result_y1 = canvas_height * UI_VICTORY_COMP_PCT["y_start"]
    result_y2 = canvas_height * UI_VICTORY_COMP_PCT["y_end"]

    return {
        "map": (int(map_x1), int(map_y1), int(map_x2), int(map_y2)),
        "result": (int(result_x1), int(result_y1), int(result_x2), int(result_y2))
    }

@contextlib.contextmanager
def suppress_stderr():
    with open(os.devnull, 'w') as devnull:
        old_stderr_fd = os.dup(sys.stderr.fileno())
        os.dup2(devnull.fileno(), sys.stderr.fileno())
        try:
            yield
        finally:
            os.dup2(old_stderr_fd, sys.stderr.fileno())
            os.close(old_stderr_fd)

def capture_screen(region: Tuple[int, int, int, int]=-1) -> np.ndarray:
    
    with suppress_stderr():
        if region == -1:
            screenshot = ImageGrab.grab()
        else:
            screenshot = ImageGrab.grab(bbox=region)
    return cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)

def display_image(image: np.ndarray, title: str = "Testimage") -> None:
    cv2.imshow(title, image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def display_image_time(image: np.ndarray, seconds:float, title: str = "Testimage"):
    cv2.imshow(title, image)
    time.sleep(seconds)
    cv2.destroyAllWindows()

def save_image(image: np.ndarray, folder: str, name: str) -> None:
    if not os.path.exists(folder):
        os.makedirs(folder)
    cv2.imwrite(os.path.join(folder, name), image)

# if __name__ == "__main__":
#     current_canvas = ImageGrab.grab().size
#     regions = calculate_regions(current_canvas, MONITOR_LEFT)
    
#     test_image = capture_screen(regions["map"])
#     display_image(test_image, "Map Region Test") 