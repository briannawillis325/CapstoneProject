import sqlite3
import pandas as pd
from pathlib import Path

# Define project directories
BASE_DIR = Path (__file__).resolve ().parent.parent

RAW_DATA = BASE_DIR / "data" / "raw_data"
PROCESSED_DATA = BASE_DIR / "data" / "processed_data"

DB = PROCESSED_DATA / "measles.db"

PROCESSED_DATA.mkdir (parents = True, exist_ok = True)


def connect_db ():
    return sqlite3.connect (DB)

def process_data (filename):
    data = pd.read_csv (RAW_DATA / filename)

    # Standardize column names
    data.columns = (
        data.columns.str.strip ()
        .str.lower ()
        .str.replace (" ", "_")
    )

    # Remove duplicate records
    data = data.drop_duplicates ()

    return data

def main ():
    map_data = process_data ("MeaslesCasesMap.csv")
    national_data = process_data ("MeaslesCasesYear.csv")

    vaccination_file = next (
        RAW_DATA.glob ("MeaslesKindergarten*.csv")
    )

    vaccination_data = process_data (vaccination_file.name)

    # Store datasets in SQLite
    with connect_db () as conn:

        map_data.to_sql ("map_cases", conn, if_exists = "replace", index = False)
        national_data.to_sql ("national_cases", conn, if_exists = "replace", index = False)
        vaccination_data.to_sql ("vaccination", conn, if_exists = "replace", index = False)

    print ("Database successfully initialized.")
    print (f"Map records: {len (map_data)}")
    print (f"National records: {len (national_data)}")
    print (f"Vaccination records: {len (vaccination_data)}")

if __name__ == "__main__":
    main ()