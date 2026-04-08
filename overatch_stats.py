import cv2
import os

#import pytesseract

import numpy as np
from PIL import ImageGrab
import re

import time
FULL_X = 9772
FULL_Y = 2400

X_SCALING = 1.63
Y_SCALING = 1.67

MONITOR_OFFSET = 4270

WIDTH = 1500 * X_SCALING
HEIGHT = 300 * Y_SCALING

REGION = (FULL_X - WIDTH, FULL_Y-HEIGHT, FULL_X - 400, FULL_Y - 100)
TESTIMAGE_PATH = 'overwatch_stats/reference_images' 

def save_image(image, path, name):
    cv2.imwrite(os.path.join(path, name), image)

def display_image(image):
    cv2.imshow("Testimage", image)
    cv2.waitKey()
    cv2.destroyAllWindows()

def capture_screen(region):
    try:
        screenshot = ImageGrab.grab(bbox=REGION)
        frame = np.array(screenshot)
        frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
        
        return frame_bgr
    except Exception as e:
        print(f"Fehler beim Capture: {e}")

# def read_image(image):
#     return pytesseract.image_to_string(image, lang='eng', config='--psm 7')

def grayscale(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return gray


def clean_text(text):
    clean_text = re.sub(r'[^a-zA-Z\s]', '', text)
    clean_text = " ".join(clean_text.split()).upper()
    return clean_text

def calculate_dhash(image):
    resized = cv2.resize(image, (9,8), interpolation=cv2.INTER_AREA)
    diff = resized[:, 1:] > resized[:, :-1]

    decimal_value = 0
    hash_list = diff.flatten()

    for i, value in enumerate(hash_list):
        if value:
            decimal_value += 2**i
    
    return hex(decimal_value)[2:].zfill(16)

def hamming_distance(hash1, hash2):
    h1 = int(hash1, 16)
    h2 = int(hash2, 16)
    
    diff = h1 ^ h2
    
    return bin(diff).count('1')

def preprocess_for_map_detection(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    _, binary = cv2.threshold(gray, 210, 255, cv2.THRESH_BINARY)
    
    kernel = np.ones((3,3), np.uint8)
    binary = cv2.dilate(binary, kernel, iterations=1)
    
    return binary

if __name__ == "__main__":
    screenshot = capture_screen(REGION)
    
    screenshot_processed = preprocess_for_map_detection(screenshot)

    current_hash = calculate_dhash(screenshot_processed)

    print("\nAktueller Hash der Region:")
    print(current_hash)

    save_image(screenshot, TESTIMAGE_PATH, "test.jpg")
    save_image(screenshot_processed, TESTIMAGE_PATH, "test_processed.jpg")
    # hash1 = calculate_dhash(preprocess_for_map_detection(cv2.imread("overwatch_stats/reference_images/BUSAN2.jpg")))
    # hash2 = calculate_dhash(preprocess_for_map_detection(cv2.imread("overwatch_stats/reference_images/BUSAN3.jpg")))
    # display_image(preprocess_for_map_detection(cv2.imread("overwatch_stats/reference_images/BUSAN3.jpg")))
    # print(hamming_distance(hash1, hash2))


