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

create_table_query = """
CREATE TABLE IF NOT EXISTS machine_data (
    udi INTEGER PRIMARY KEY,
    product_id VARCHAR(20),
    type VARCHAR(5),
    air_temperature FLOAT,
    process_temperature FLOAT,
    rotational_speed INTEGER,
    torque FLOAT,
    tool_wear INTEGER,
    machine_failure INTEGER,
    twf INTEGER,
    hdf INTEGER,
    pwf INTEGER,
    osf INTEGER,
    rnf INTEGER
);
"""

with engine.connect() as conn:
    conn.execute(text(create_table_query))
    conn.commit()
    print("Table machine_data créée avec succès !")