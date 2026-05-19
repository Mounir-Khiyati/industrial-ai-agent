from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

engine = create_engine(f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

def run_query(sql: str):
    with engine.connect() as conn:
        result = conn.execute(text(sql))
        rows = result.fetchall()
        return rows

if __name__ == "__main__":
    print("=== Test de requêtes ===")
    
    print("\n1. Nombre total de pannes :")
    result = run_query("SELECT COUNT(*) FROM machine_data WHERE machine_failure = 1")
    print(f"   {result[0][0]} pannes")

    print("\n2. Température moyenne de l'air :")
    result = run_query("SELECT ROUND(AVG(air_temperature)::numeric, 2) FROM machine_data")
    print(f"   {result[0][0]} K")

    print("\n3. Top 3 des types de machines avec le plus de pannes :")
    result = run_query("""
        SELECT type, COUNT(*) as nb_pannes 
        FROM machine_data 
        WHERE machine_failure = 1 
        GROUP BY type 
        ORDER BY nb_pannes DESC 
        LIMIT 3
    """)
    for row in result:
        print(f"   Type {row[0]} : {row[1]} pannes")