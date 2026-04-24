import os
import json
import cv2
import image_analysis
from typing import Dict, List, Tuple

def load_hash_db(file_path: str) -> Dict[str, str]:
    if not os.path.exists(file_path):
        return {}
    with open(file_path, "r") as file:
        return json.load(file)

def save_hash_db(hash_db: Dict[str, str], file_path: str) -> None:
    with open(file_path, "w") as file:
        json.dump(hash_db, file, indent=4)

def create_hash_db_from_folder(folder_path: str) -> Dict[str, str]:
    hash_db = {}
    for filename in os.listdir(folder_path):
        if filename.endswith(".jpg"):
            img = cv2.imread(os.path.join(folder_path, filename))
            clean_img = image_analysis.preprocess_for_map_detection(img)
            hash_db[filename[:-4]] = image_analysis.calculate_dhash(clean_img)
    return hash_db

def find_collisions(hash_db: Dict[str, str], threshold: int) -> List[Tuple[str, str, int]]:
    import itertools
    collisions = []
    for (name_a, hash_a), (name_b, hash_b) in itertools.combinations(hash_db.items(), 2):
        dist = image_analysis.calculate_hamming_distance(hash_a, hash_b)
        if dist <= threshold:
            collisions.append((name_a, name_b, dist))
    return collisions

def recalculate_hash_db(folder_path: str):
    db_path = "maps_hashcodes_new.json"
    db = data_manager.create_hash_db_from_folder(folder_path)
    data_manager.save_hash_db(db, db_path)
