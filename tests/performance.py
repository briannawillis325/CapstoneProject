import time
import requests
from statistics import mean

BASE_URL = "http://127.0.0.1:8000"

endpoints = [
    "/data/map",
    "/data/national",
    "/data/vaccination"
]

for endpoint in endpoints:

    response_times = []

    for i in range (30):

        start = time.perf_counter ()

        response = requests.get (
            BASE_URL + endpoint,
            timeout = 10
        )

        response.raise_for_status ()
        data = response.json ()

        end = time.perf_counter ()

        response_times.append ((end - start) * 1000)

    print (f"\nEndpoint: {endpoint}")
    print (f"Records: {len (data)}")
    print (f"Average: {mean (response_times):.2f} ms")
    print (f"Minimum: {min (response_times):.2f} ms")
    print (f"Maximum: {max (response_times):.2f} ms")