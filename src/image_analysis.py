import cv2
import numpy as np
from typing import Tuple, Dict

def convert_to_grayscale(image: np.ndarray) -> np.ndarray:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return gray

def crop_to_content(binary_image: np.ndarray) -> np.ndarray:
    """
    Findet alle weißen Pixel und schneidet das Bild exakt auf diese Größe zu.
    Verhindert, dass schwarze Ränder den Hash verfälschen.
    """
    coords = cv2.findNonZero(binary_image)
    if coords is None:
        return binary_image # Falls Bild leer ist
        
    x, y, w, h = cv2.boundingRect(coords)
    return binary_image[y:y+h, x:x+w]

def preprocess_for_detection(image: np.ndarray) -> np.ndarray:
    gray = convert_to_grayscale(image)

    _, binary = cv2.threshold(gray, 230, 255, cv2.THRESH_BINARY)
    
    kernel = np.ones((2, 2), np.uint8)
    binary = cv2.morphologyEx(binary, cv2.MORPH_OPEN, kernel)
    
    # 3. Konturen-Filterung: Nur Flächen behalten, die groß genug sind
    # Löscht alels kleiner als 20 Pixel
    contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for cnt in contours:
        if cv2.contourArea(cnt) < 20:
            cv2.drawContours(binary, [cnt], -1, 0, -1) # Mit Schwarz übermalen
            
    cropped_image = crop_to_content(binary)
    return cv2.copyMakeBorder(cropped_image, 2, 2, 2, 2, cv2.BORDER_CONSTANT, value=0)

def calculate_dhash(image: np.ndarray, hash_size: int = 16) -> str:
    resized = cv2.resize(image, (hash_size + 1, hash_size), interpolation=cv2.INTER_AREA)
    diff = resized[:, 1:] > resized[:, :-1]
    
    decimal_value = 0
    for i, value in enumerate(diff.flatten()):
        if value:
            decimal_value += 2**i
            
    return hex(decimal_value)[2:].zfill((hash_size * hash_size) // 4)

def calculate_hamming_distance(hash1: str, hash2: str) -> int:
    h1 = int(hash1, 16)
    h2 = int(hash2, 16)
    diff = h1 ^ h2
    return bin(diff).count('1')

def find_match_in_db(current_hash: str, hash_db: Dict[str, str], threshold: int) -> str:
    for name, db_hash in hash_db.items():
        if calculate_hamming_distance(current_hash, db_hash) < threshold:
            return name
    return None

def display_image(image: np.ndarray, title: str = "Testimage") -> None:
    cv2.imshow(title, image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()