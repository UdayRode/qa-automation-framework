import os
import pytest
from dotenv import load_dotenv
from clients.booking_client import BookingClient

load_dotenv()

NEW_BOOKING = {
    "firstname": "John",
    "lastname": "Tester",
    "totalprice": 150,
    "depositpaid": True,
    "bookingdates": {"checkin": "2026-12-20", "checkout": "2026-12-22"},
    "additionalneeds": "Breakfast",
}


@pytest.fixture(scope="session")
def client(env_config):                                   # 🌍 uses your --env setting!
    return BookingClient(env_config["api_url"])


@pytest.fixture(scope="session")
def token(client):
    response = client.get_token(os.getenv("BOOKER_USERNAME"), os.getenv("BOOKER_PASSWORD"))
    body = response.json()
    assert "token" in body, f"API login failed: {body}"
    return body["token"]


@pytest.fixture
def booking_id(client, token):
    response = client.create_booking(NEW_BOOKING)
    booking_id = response.json()["bookingid"]
    yield booking_id
    client.delete_booking(booking_id, token)              # 🧹 cleanup in ONE line