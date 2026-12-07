import os
import pytest
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://restful-booker.herokuapp.com"


@pytest.fixture(scope="session")
def token():
    response = requests.post(
        f"{BASE_URL}/auth",
        json={"username": os.getenv("BOOKER_USERNAME"), "password": os.getenv("BOOKER_PASSWORD")},
    )
    return response.json()["token"]               # 🎟️ log in once per run


@pytest.fixture
def booking_id(token):                            # 👈 1. now asks for the token
    new_booking = {
        "firstname": "John",
        "lastname": "Tester",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2026-12-20", "checkout": "2026-12-22"},
        "additionalneeds": "Breakfast",
    }
    response = requests.post(f"{BASE_URL}/booking", json=new_booking,
                             headers={"Accept": "application/json"})
    booking_id = response.json()["bookingid"]
    yield booking_id                              # 👈 2. ⏸️ the test runs here

    requests.delete(                              # 👈 3. 🧹 cleanup, even if the test fails
        f"{BASE_URL}/booking/{booking_id}",
        headers={"Cookie": f"token={token}"},
    )