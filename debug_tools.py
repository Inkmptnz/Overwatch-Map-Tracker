import cv2
import numpy as np
import screen_utils
import image_analysis
import os

def debug_compare_images(image_path: str) -> None:
    original = cv2.imread(image_path)
    if original is None:
        return
    cleaned = image_analysis.preprocess_for_map_detection(original)
    target_height = original.shape[0]
    aspect_ratio = cleaned.shape[1] / cleaned.shape[0]
    target_width = int(target_height * aspect_ratio)
    cleaned_resized = cv2.resize(cleaned, (target_width, target_height), interpolation=cv2.INTER_NEAREST)
    
    cleaned_bgr = cv2.cvtColor(cleaned_resized, cv2.COLOR_GRAY2BGR)
    
    comparison = np.hstack((original, cleaned_bgr))
    screen_utils.display_image(comparison, f"Links: Original | Rechts: Bereinigt (skaliert) - {os.path.basename(image_path)}")

def capture_debug_screenshot(region: tuple, filename: str, folder: str = "debug_captures") -> None:
    if not os.path.exists(folder):
        os.makedirs(folder)
        
    image = screen_utils.capture_screen(region)
    path = os.path.join(folder, filename)
    cv2.imwrite(path, image)
    print(f"Debug-Screenshot gespeichert: {path}")

if __name__ == "__main__":
    # Beispiel-Anwendung:
    # 1. Teste ein gespeichertes Bild (z.B. Ilios)
    # debug_compare_images("reference_images/ILIOS.jpg")
    
    # 2. Mache einen schnellen Screenshot der Map-Region zum Prüfen der Ausrichtung
    # canvas = ImageGrab.grab().size
    # regions = screen_utils.calculate_regions(canvas, screen_utils.MONITOR_LEFT)
    # capture_debug_screenshot(regions["map"], "current_map_alignment.jpg")
    pass