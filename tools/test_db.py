from src import database_manager

test_data = {
    "map": "TEST_MAP",
    "result": "WIN",
    "duration": 123
}

print("Starte Datenbank-Test...")

if database_manager.save_match(test_data):
    print("ERFOLG: Die Daten wurden in Postgres geschrieben!")
else:
    print("FEHLER: Verbindung zur Datenbank fehlgeschlagen.")