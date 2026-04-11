import numpy as np
from typing import Tuple, Dict

def convert_to_grayscale(image: np.ndarray) -> np.ndarray:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return gray

def preprocess_for_map_detection(image: np.ndarray) -> np.ndarray:
    gray = convert_to_grayscale(image)
    _, binary = cv2.threshold(gray, 210, 255, cv2.THRESH_BINARY)
    kernel = np.ones((3, 3), np.uint8)

    return cv2.dilate(binary, kernel, iterations=1)

def calculate_dhash(image: np.ndarray) -> str:
    resized = cv2.resize(image, (9, 8), interpolation=cv2.INTER_AREA)
    diff = resized[:, 1:] > resized[:, :-1]
    
    decimal_value = 0
    for i, value in enumerate(diff.flatten()):
        if value:
            decimal_value += 2**i
            
    return hex(decimal_value)[2:].zfill(16)

def calculate_hamming_distance(hash1: str, hash2: str) -> int:
    h1 = int(hash1, 16)
    h2 = int(hash2, 16)
    diff = h1 ^ h2
    return bin(diff).count('1')


def create_image_hashcode_map(path_to_images: str) -> Dict[str, str]:
    directory = os.fsencode(path_to_images)

    dict_json = {}

    for image in os.listdir(directory):
        filename = os.fsdecode(image)

        if not filename.endswith(".jpg"):
            raise Exception("All files in directory have to be .jpg.")
        
        image_cv2 = cv2.imread(f"{path_to_images}/{filename}")
        image_preprocessed = preprocess_for_map_detection(image_cv2)

        hash_code = calculate_dhash(image_preprocessed)
        map = filename[0:-4]

        dict_json[map] = hash_code

    return dict_json

def export_map_to_json(dict: Dict[str, str], name: str, path: str) -> none:
    with open(name, 'w') as fp:
        json.dump(dict, fp)