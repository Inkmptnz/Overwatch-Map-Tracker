import cv2
import os
import numpy as np
from PIL import ImageGrab
import re
import json
import time

from typing import Tuple, Dict
import itertools

import screen_utils
import analyse_image


MAP_IMAGE_PATH = "reference_images"
CANVAS_SIZE = (9772, 2400) # !!! Muss noch dynamisch gemacht werden temporär fest gesetzt für schnelle Start
    
def find_hash_collisions(hash_map: dict[str, str], threshold: int) -> list[tuple[str, str, int]]:
    collisions = []
    map_names = list(hash_map.keys())
    
    for map_a, map_b in itertools.combinations(map_names, 2):
        distance = calculate_hamming_distance(hash_map[map_a], hash_map[map_b])
        
        if distance <= threshold:
            collisions.append((map_a, map_b, distance))
            
    return collisions

def run_collision_test(file_path: str, max_distance: int):
    with open(file_path, "r") as file:
        hash_map = json.load(file)
    
    results = find_hash_collisions(hash_map, max_distance)
    
    if not results:
        print(f"Keine Kollisionen bei Schwellenwert {max_distance} gefunden.")
        return

    for map_a, map_b, dist in results:
        print(f"Kollision: '{map_a}' und '{map_b}' (Distanz: {dist})")

if __name__ == "__main__":
    run_collision_test("maps_hashcodes.json", 10)


