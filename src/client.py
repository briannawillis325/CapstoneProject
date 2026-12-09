import requests
import pandas as pd

BASE_URL = "http://127.0.0.1:8000"

# Retrieve data from the FastAPI backend
def get_data (endpoint):
    response = requests.get (
        f"{BASE_URL}/{endpoint}",
        timeout = 10
    )

    response.raise_for_status ()

    # Convert JSON response into a Pandas DataFrame
    return pd.DataFrame (response.json ())

# Retrieve the three processed datasets
map_data = get_data ("data/map")
national_data = get_data ("data/national")
vaccination_data = get_data ("data/vaccination")