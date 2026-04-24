import screen_utils
import image_analysis
import data_manager
import debug_tools
import rebuild_db

import cv2
import time
from typing import Dict


match_state = 'IDLE' # IDLE, MATCH_START, INGAME
HASH_DB = data_manager.load_hash_db("maps_hashcodes.json")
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

def update():
    '''
    What I should Track:
        - Win, Loose, Draw?
        - Date for history + time?
        - Comp?
        - Length of Match?
        -
    '''
    #intervall = 0.2 # get_check_time_gamestate(match_state)
    #minimum_length_match_seconds = 300

    while True:
        star_time = time.time()

        if match_state == 'IDLE':
            capture = screen_utils.capture_screen(REGIONS["map"])
            print("Screenshot")
            hashcode_map = image_analysis.calculate_dhash(image_analysis.preprocess_for_map_detection(capture))
        # elif match_state == 'MATCH_START':
        #     capture = capture_screen(MATCH_RANGE_REGION)
        # elif match_state == 'INGAME':
        #     capture = capture_screen(RESULT_REGION)
        
        found_map = get_matching_map(hashcode_map, 40)
        print(get_similarty_for_map(hashcode_map, 'ILIOS'))
        if found_map:
            print(found_map)

        #elapsed = time.time() -  star_time
        
        #time.sleep(max(0, intervall - elapsed))

def main():
    #rebuild_db.rebuild_and_validate()
    #debug_tools.capture_debug_screenshot(REGIONS["map"], "test.jpg")
    #debug_tools.debug_compare_images("debug_captures/test.jpg")
    
    update()




if __name__ == "__main__":
    main()


