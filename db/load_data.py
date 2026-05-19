from sqlalchemy import create_engine
from dotenv import load_dotenv
import pandas as pd
import os

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

engine = create_engine(f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

df = pd.read_csv("data/data 10K.csv")

df.columns = [
    "udi", "product_id", "type", "air_temperature",
    "process_temperature", "rotational_speed", "torque",
    "tool_wear", "machine_failure", "twf", "hdf", "pwf", "osf", "rnf"
]

df.to_sql("machine_data", engine, if_exists="replace", index=False)

print(f"{len(df)} lignes chargées dans PostgreSQL avec succès !")