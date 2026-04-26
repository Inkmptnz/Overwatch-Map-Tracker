from src import screen_utils, image_analysis, data_manager, database_manager
from tools import debug_tools, rebuild_db

from PIL import ImageGrab
import cv2
import time
from typing import Dict


HASH_DB = data_manager.load_hash_db("hashcodes.json")
REGIONS = screen_utils.calculate_regions((9772, 2400), {"width": 2560, "height": 1440, "scaling": 1.2})

def setup_environment():
    return {
        "regions": screen_utils.calculate_regions((9772, 2400), screen_utils.MONITOR_LEFT),
        "hash_db": data_manager.load_hash_db("data/hashcodes.json"),
        "threshold": 60
    }

def run_detection_loop(config: dict):
    state = "IDLE"
    start_time = 0
    current_map = ""
    MAP_RESET_THRESHOLD = 30

    while True:
        full_screenshot = screen_utils.capture_screen()

        hashcode_map = extract_hash_from_region(full_screenshot, config["regions"]["map"])
        hashcode_result = extract_hash_from_region(full_screenshot, config["regions"]["result"])            
        
        found_map = image_analysis.find_match_in_db(hashcode_map, config["hash_db"], config["threshold"])
        found_result = image_analysis.find_match_in_db(hashcode_result, config["hash_db"], config["threshold"])
        
        if state == "IDLE":
            if found_map:
                current_map, start_time, state = found_map, time.time(), "INGAME"        
                print(f"Match-Start auf {current_map}")

        elif state == "INGAME":
            if found_result:
                handle_match_end(current_map, found_result, start_time)
                state = "IDLE"            
            elif found_map and (time.time() - start_time > MAP_RESET_THRESHOLD):
                print(f"Neustart/Wechsel erkannt. Neue Map: {found_map}")
                current_map, start_time = found_map, time.time()
                
def extract_hash_from_region(screenshot, region):
    cutout = screenshot[region[1]:region[3], region[0]:region[2]]
    processed = image_analysis.preprocess_for_detection(cutout)
    return image_analysis.calculate_dhash(processed)

def handle_match_end(map_name, result, start_time):
    duration = int(time.time() - start_time)
    
    match_info = {
        "map": map_name,
        "result": result,
        "duration": duration
    }

    database_manager.save_match(match_info)
    print(f"Match geloggt: {result} auf {map_name} ({duration}s)")

def main():
    # rebuild_db.rebuild_and_validate()
    # debug_tools.capture_debug_screenshot(REGIONS["map"], "ANTARCTIC_PENINSULA.jpg")
    # debug_tools.debug_compare_images("debug_captures/test.jpg")
    # name = "defeat_light.jpg"
    # debug_tools.capture_debug_screenshot(REGIONS["result"], name)
    # debug_tools.debug_compare_images(f"debug_captures/{name}")
    # screen_utils.display_image(screen_utils.capture_screen(REGIONS["result"]))
    config = setup_environment()
    
    try:
        run_detection_loop(config)
    except KeyboardInterrupt:
        print("\nProgramm beendet.")

if __name__ == "__main__":
    main()


