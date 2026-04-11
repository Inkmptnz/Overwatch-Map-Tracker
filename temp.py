def check_time_seconds(state):
    if state == 'IDLE':
        return 2.0
    elif state == 'Ingame':
        return 1.0
    else:
        return 1.0

match_state = 'IDLE' # IDLE, MATCH_START, INGAME

def get_matching_map(hashcode_map, path):
    with open(path, "r") as file:
        maps_hascodes = json.load(file)

    for map in maps_hascodes:
        similarity = hamming_distance(hashcode_map, maps_hascodes[map])
        if similarity < 10:
            return map
        
    return None

def update():
    '''
    What I should Track:
        - Win, Loose, Draw?
        - Date for history + time?
        - Comp?
        - Length of Match?
        -
    '''
    intervall = check_time_seconds(match_state)

    while True:
        star_time = time.time()

        if match_state == 'IDLE':
            capture = capture_screen(MAP_REGION)
            hashcode_map = calculate_dhash(preprocess_for_map_detection(capture))
        # elif match_state == 'MATCH_START':
        #     capture = capture_screen(MATCH_RANGE_REGION)
        # elif match_state == 'INGAME':
        #     capture = capture_screen(RESULT_REGION)
        
        found_map = get_matching_map(hashcode_map, "maps_hashcodes.json")

        if found_map:
            print(found_map)

        elapsed = time.time() -  star_time
        
        time.sleep(max(0, intervall - elapsed))