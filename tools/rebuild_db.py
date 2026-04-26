from src import data_manager, image_analysis
import os, cv2, itertools

def rebuild_and_validate():
    db_path = "data/hashcodes.json"
    reference_folder = "data/reference_images"
    
    print("Generiere neue Hash-Datenbank...")
    new_db = generate_hashes_from_folder(reference_folder)
    
    data_manager.save_hash_db(new_db, db_path)
    print(f"Datenbank erfolgreich in {db_path} gespeichert ({len(new_db)} Maps).")
    

    print("\nPrüfe auf Kollisionen (Schwellenwert 50)...")
    collisions = data_manager.find_collisions(new_db, 50)
    
    if not collisions:
        distances = [image_analysis.calculate_hamming_distance(new_db[a], new_db[b]) 
                     for a, b in itertools.combinations(new_db.keys(), 2)]
        print(f"Minimale Distanz zwei verschiedener maps: {min(distances)}")
    else:
        for a, b, dist in collisions:
            print(f"WARNUNG: '{a}' und '{b}' sind sich zu ähnlich! Distanz: {dist}")

def generate_hashes_from_folder(folder_path: str) -> dict[str, str]:
    hash_database = {}

    for filename in os.listdir(folder_path):
        if not filename.lower().endswith(".jpg"):
            print("Warning: there are non jpg files in reference images.")
            continue

        path = os.path.join(folder_path, filename)
        image = cv2.imread(path)

        if image is None:
            continue
        
        processed = image_analysis.preprocess_for_detection(image)
        hash_value = image_analysis.calculate_dhash(processed)

        map_name = os.path.splitext(filename)[0]
        hash_database[map_name] = hash_value

    return hash_database

if __name__ == "__main__":
    rebuild_and_validate()