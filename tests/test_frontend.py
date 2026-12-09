from pathlib import Path
from unittest.mock import MagicMock, patch
from streamlit.testing.v1 import AppTest

CLIENT_PATH = Path(__file__).resolve().parents[1] / "src" / "client.py"

F_Map = [
    {"location": "Massachusetts", "2026": 5},
    {"location": "California", "2026": 12},
]

F_Nat = [
    {"year": 2023, "cases": 59},
    {"year": 2024, "cases": 285},
]

F_Vax = [
    {"location": state, "school_year": "2025-26", "estimated_percent_vaccinated": "94.5%"}
    for state in ["Massachusetts", "California", "Texas", "Idaho", "New York", "Florida"]
]

def fake_api_res(url, *args, **kwargs):
    resp = MagicMock(status_code=200)
    if "/data/map" in url:
        resp.json.return_value = F_Map
    elif "/data/national" in url:
        resp.json.return_value = F_Nat
    elif "/data/vaccination" in url:
        resp.json.return_value = F_Vax
    return resp

@patch("requests.get", side_effect=fake_api_res)
def test_frontend(mock_get):
    app = AppTest.from_file(str(CLIENT_PATH)).run(timeout=30)
    assert not app.exception