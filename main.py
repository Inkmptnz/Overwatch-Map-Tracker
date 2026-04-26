from src import screen_utils, image_analysis, data_manager
from tools import debug_tools, rebuild_db

from PIL import ImageGrab
import cv2
import time
from typing import Dict


HASH_DB = data_manager.load_hash_db("hashcodes.json")
REGIONS = screen_utils.calculate_regions((9772, 2400), {"width": 2560, "height": 1440, "scaling": 1.2})

def get_check_time_gamestate(state: str) -> float:
    if state == 'IDLE':
        return 2.0
    elif state == 'Ingame':
        return 1.0
    else:
        return 1.0


def get_matching_map(hashcode_map: str, minimum_similarity: int) -> None:
    for map in HASH_DB:
        similarity = image_analysis.calculate_hamming_distance(hashcode_map, HASH_DB[map])
        
        if similarity < minimum_similarity:            
            return map

def get_similarty_for_map(hashcode_map: str, map):
    return image_analysis.calculate_hamming_distance(hashcode_map, HASH_DB[map])

def update(max_map_distance: int):
    '''
    What I should Track:
        - Win, Loose, Draw?
        - Date for history + time?
        - Comp?
        - Length of Match?
        -
    '''

    match_state = "IDLE" # IDLE, INGAME
    map_coordinates = REGIONS["map"]
    result_coordinates = REGIONS["result"]
    last_found_map = ""
    while True:
        screenshot = screen_utils.capture_screen()
        print("Screenshot")
        
        if match_state == "IDLE":
            screenshot_map_cutout = screenshot[map_coordinates[1]:map_coordinates[3], map_coordinates[0]:map_coordinates[2]]
            hashcode_map = image_analysis.calculate_dhash(image_analysis.preprocess_for_detection(screenshot_map_cutout))

            found_map = get_matching_map(hashcode_map, max_map_distance)
            if found_map:
                print(found_map)
                last_found_map = found_map
                match_state = "INGAME"

        elif match_state == "INGAME":
            screenshot_result_cutout = screenshot[result_coordinates[1]:result_coordinates[3], result_coordinates[0]:result_coordinates[2]]
            hashcode_result = image_analysis.calculate_dhash(image_analysis.preprocess_for_detection(screenshot_result_cutout))
            
            found_result = get_matching_map(hashcode_result, max_map_distance)

            if found_result:
                print(found_result)
                match_state = "IDLE"

def main():
    # rebuild_db.rebuild_and_validate()
    # debug_tools.capture_debug_screenshot(REGIONS["map"], "ANTARCTIC_PENINSULA.jpg")
    # debug_tools.debug_compare_images("debug_captures/test.jpg")
    # name = "defeat_light.jpg"
    # debug_tools.capture_debug_screenshot(REGIONS["result"], name)
    # debug_tools.debug_compare_images(f"debug_captures/{name}")
    # screen_utils.display_image(screen_utils.capture_screen(REGIONS["result"]))
    
    update(60)

if __name__ == "__main__":
    main()


