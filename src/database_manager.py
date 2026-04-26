import psycopg2
from typing import Dict

import os
from dotenv import load_dotenv

DB_PARAMS = {
    "host": "localhost",
    "database": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD")
}


def save_match(match_info: Dict):
    """
    Side Effect: Speichert Match-Daten in der Postgres-Datenbank.
    Nutzt das 'Context Manager' Pattern für sichere Verbindungen.
    """
    sql = """
        INSERT INTO matches (map_name, result, duration_seconds)
        VALUES (%s, %s, %s);
    """
    
    try:
        with psycopg2.connect(**DB_PARAMS) as conn:
            with conn.cursor() as cur:

                cur.execute(sql, (
                    match_info["map"],
                    match_info["result"],
                    match_info["duration"],
                ))

                print("Datenbank: Match erfolgreich geloggt.")
                
    except Exception as e:
        print(f"Datenbankfehler: {e}")