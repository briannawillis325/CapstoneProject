import sqlite3
import os
import secrets
from pathlib import Path
from fastapi import FastAPI, HTTPException, Header, Depends
from pydantic import BaseModel, Field

app = FastAPI (title = 'National Measles Information API')
DB = Path (__file__).resolve ().parent.parent / 'data' / 'processed_data' / 'measles.db'

def connect_db ():
    if not DB.exists ():
        raise HTTPException (503, 'Run src/main.py first.')
    conn = sqlite3.connect (DB)
    conn.row_factory = sqlite3.Row
    return conn

def run_query (sql, params = ()):
    with connect_db () as conn:
        return [dict (row) for row in conn.execute (sql, params).fetchall ()]

def write_query (sql, params = ()):
    with connect_db () as conn:
        count = conn.execute (sql, params).rowcount
        if count == 0:
            raise HTTPException (404, 'Record not found.')
        return {'rows_affected': count}

def require_key (x_api_key: str = Header (default = '')):
    key = os.getenv ('MEASLES_API_KEY')
    if not key or not secrets.compare_digest (key, x_api_key):
        raise HTTPException (403, 'Write access denied.')

class MapUpdate (BaseModel):
    year: int
    cases: int = Field (ge = 0)

class NationalCase (BaseModel):
    filter: str
    cases: int = Field (ge = 0)

class NationalUpdate (NationalCase):
    year: int

@app.get ('/')
def root_route ():
    return {'message': 'National Measles Information API'}

@app.get ('/data/map')
def get_map ():
    return run_query ('SELECT * FROM map_cases')

@app.get ('/data/map/{location}/{year}')
def get_map_location (location: str, year: int):
    data = run_query ('SELECT * FROM map_cases WHERE location = ? AND year = ?', (location, year))
    if not data:
        raise HTTPException (404, 'Record not found.')
    return data

@app.delete ('/data/map/{location}/{year}', dependencies = [Depends (require_key)])
def delete_map_year (location: str, year: int):
    return write_query ('DELETE FROM map_cases WHERE location = ? AND year = ?', (location, year))

@app.delete ('/data/map/{location}', dependencies = [Depends (require_key)])
def delete_map_location (location: str):
    return write_query ('DELETE FROM map_cases WHERE location = ?', (location,))

@app.patch ('/data/map/{location}', dependencies = [Depends (require_key)])
def update_map (location: str, data: MapUpdate):
    if data.year not in (2024, 2025, 2026):
        raise HTTPException (422, 'Year must be 2024, 2025 or 2026.')
    return write_query (f'UPDATE map_cases SET "{data.year}" = ? WHERE location = ? AND year = ?', (data.cases, location, data.year))

@app.get ('/data/national')
def get_national ():
    return run_query ('SELECT * FROM national_cases')

@app.put ('/data/national/{year}', dependencies = [Depends (require_key)])
def update_national (year: int, data: NationalCase):
    return write_query ('UPDATE national_cases SET cases = ? WHERE year = ? AND filter = ?', (data.cases, year, data.filter))

@app.post ('/data/national/{year}', status_code = 201, dependencies = [Depends (require_key)])
def add_national (year: int, data: NationalCase):
    with connect_db () as conn:
        conn.execute ('BEGIN IMMEDIATE')
        if conn.execute ('SELECT 1 FROM national_cases WHERE year = ? AND filter = ?', (year, data.filter)).fetchone ():
            raise HTTPException (409, 'Record already exists.')
        conn.execute ('INSERT INTO national_cases (year, filter, cases) VALUES (?, ?, ?)', (year, data.filter, data.cases))
    return {'year': year, 'filter': data.filter, 'cases': data.cases}

@app.patch ('/data/national', dependencies = [Depends (require_key)])
def patch_national (data: NationalUpdate):
    return update_national (data.year, data)

@app.delete ('/data/national/{year}', dependencies = [Depends (require_key)])
def delete_national (year: int, filter: str):
    return write_query ('DELETE FROM national_cases WHERE year = ? AND filter = ?', (year, filter))

@app.get ('/data/vaccination')
def get_vaccination ():
    return run_query ('SELECT * FROM vaccination')