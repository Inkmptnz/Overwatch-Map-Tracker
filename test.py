from PIL import ImageGrab
import numpy as np

# Capture everything without a bbox to see the "Full Canvas"
full_capture = ImageGrab.grab(bbox=None)
width, height = full_capture.size

print(f"Full Desktop Logical Resolution: {width}x{height}")

# If you convert to OpenCV
frame = np.array(full_capture)
print(f"NumPy Array Shape (H, W, C): {frame.shape}")