import cv2
import numpy as np
import pytesseract
from PIL import ImageGrab
import os
import re
# 3440 x 1440 * 1.25= 4300 x 1800
# 2560 x 1440 * 1.2 = 3072 x 1728
# FULL_X_ORIGINAL = 3440 + 2560 = 6000
# FULL_Y_ORIGINAL = 1440




def diagnose_capture():
    try:
        screenshot = ImageGrab.grab(bbox=TEST_REGION)
        
        frame = np.array(screenshot)
        frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
        gray = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2GRAY)
        width, height = screenshot.size
        print(f"Auflösung (PIL): {width}x{height}")
        cv2.imshow("Wayland Capture Test", gray)
        
        cv2.waitKey(0)
        cv2.destroyAllWindows()

    except Exception as e:
        print(f"Fehler beim Capture: {e}")
        print("Hinweis: Stelle sicher, dass 'xdg-desktop-portal' läuft.")

DUMMY_FILE = "overwatch_stats/Testimages/.jpg"


def read_dummy_image():
    if not os.path.exists(DUMMY_FILE ):
        print(f"❌ Fehler: Datei '{DUMMY_FILE}' nicht gefunden!")
        return
    img = cv2.imread(DUMMY_FILE )

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    text = pytesseract.image_to_string(gray, lang='eng', config='--psm 6')
    
    print("-" * 30)
    print(f"DATEI: {DUMMY_FILE}")
    print(f"ERKANNT-ROH:\n{text}")
    print("-" * 30)

    clean_text = re.sub(r'[^a-zA-Z\s]', '', text)
    clean_text = " ".join(clean_text.split()).upper()

    print(f"ERKANNT-BEREINIGT: '{clean_text}'")

if __name__ == "__main__":
    read_dummy_image()
