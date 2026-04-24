import data_manager
import os

def rebuild_and_validate():
    db_path = "maps_hashcodes.json"
    reference_folder = "reference_images"
    
    print("Generiere neue Hash-Datenbank...")
    new_db = data_manager.create_hash_db_from_folder(reference_folder)
    
    data_manager.save_hash_db(new_db, db_path)
    print(f"Datenbank erfolgreich in {db_path} gespeichert ({len(new_db)} Maps).")
    

    print("\nPrüfe auf Kollisionen (Schwellenwert 50)...")
    collisions = data_manager.find_collisions(new_db, 50)
    
    if not collisions:
        print("Erfolg: Alle Maps sind eindeutig voneinander unterscheidbar!")
        # Zeige die durchschnittliche Qualität (Minimale Distanz)
        import itertools
        import image_analysis
        distances = [image_analysis.calculate_hamming_distance(new_db[a], new_db[b]) 
                     for a, b in itertools.combinations(new_db.keys(), 2)]
        print(f"Minimale Distanz zwei verschiedener maps: {min(distances)}")
    else:
        for a, b, dist in collisions:
            print(f"WARNUNG: '{a}' und '{b}' sind sich zu ähnlich! Distanz: {dist}")

if __name__ == "__main__":
    rebuild_and_validate()