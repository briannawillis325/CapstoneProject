import sqlite3
import sys
from pathlib import Path
import pytest
from fastapi.testclient import TestClient

sys.path.insert (0, str (Path (__file__).resolve ().parents[1] / 'src'))
import server

@pytest.fixture
def client (tmp_path, monkeypatch):
    db = tmp_path / 'test.db'
    with sqlite3.connect (db) as conn:
        conn.executescript ('''CREATE TABLE map_cases (location TEXT, year INTEGER, "2024" INTEGER, "2025" INTEGER, "2026" INTEGER);
        INSERT INTO map_cases VALUES ('Georgia', 2025, 1, 2, 3);
        CREATE TABLE national_cases (filter TEXT, year INTEGER, cases INTEGER);
        INSERT INTO national_cases VALUES ('Total', 2025, 10);
        CREATE TABLE vaccination (location TEXT);
        INSERT INTO vaccination VALUES ('Georgia');''')
    monkeypatch.setattr (server, 'DB', db)
    monkeypatch.setenv ('MEASLES_API_KEY', 'test-key')
    return TestClient (server.app)

def test_reads (client):
    for route in ('/', '/data/map', '/data/national', '/data/vaccination', '/data/map/Georgia/2025'):
        assert client.get (route).status_code == 200
    assert client.get ('/data/map/Unknown/2025').status_code == 404

def test_writes (client):
    route = '/data/national/2025'
    body = {'filter': 'Total', 'cases': 12}
    assert client.put (route, json = body).status_code == 403
    headers = {'X-API-Key': 'test-key'}
    assert client.put (route, json = body, headers = headers).status_code == 200
    assert client.get ('/data/national').json ()[0]['cases'] == 12
    assert client.post (route, json = body, headers = headers).status_code == 409
    assert client.patch ('/data/map/Georgia', json = {'year': 2025, 'cases': 7}, headers = headers).status_code == 200
    assert client.get ('/data/map/Georgia/2025').json ()[0]['2025'] == 7
    assert client.delete (route + '?filter=Total', headers = headers).status_code == 200