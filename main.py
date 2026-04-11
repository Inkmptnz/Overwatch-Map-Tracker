import screen_utils
import image_analysis
import data_manager




def main():
    db_path = "maps_hashcodes.json"
    db = data_manager.create_hash_db_from_folder("reference_images")
    data_manager.save_hash_db(db, db_path)
    
    db = data_manager.load_hash_db(db_path)

    collisions = data_manager.find_collisions(db, 40)
    for a, b, d in collisions:
        print(f"Warnung: {a} und {b} sind zu ähnlich (Distanz {d})")

if __name__ == "__main__":
    main()


