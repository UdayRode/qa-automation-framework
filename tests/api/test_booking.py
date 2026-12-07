import requests
import os
from dotenv import load_dotenv
load_dotenv()

BASE_URL = "https://restful-booker.herokuapp.com"


def test_get_token():
    response = requests.post(
        f"{BASE_URL}/auth",
        json={
            "username": os.getenv("BOOKER_USERNAME"),
            "password": os.getenv("BOOKER_PASSWORD"),
        },
    )

    assert response.status_code == 200
    token = response.json()["token"]
    print(f"\n🎟️ Token: {token}")

    assert len(token) > 0


# def test_get_booking():
#     response = requests.get(
#         f"{BASE_URL}/booking/2",
#         headers={"Accept": "application/json"},   # 📝 "I want JSON"
#     )

#     assert response.status_code == 200           # ✅ check the code


def test_get_booking():
    response = requests.get(
        f"{BASE_URL}/booking/2",
        headers={"Accept": "application/json"},
    )

    assert response.status_code == 200

    booking = response.json()                      # 📦 turn the reply into a Python dict
    print(booking)

    assert "firstname" in booking                   # field exists?
    assert isinstance(booking["totalprice"], int)   # price is a number?
    assert "checkin" in booking["bookingdates"]     # nested field exists?


def test_get_first_booking_from_list():
    list_response = requests.get(f"{BASE_URL}/booking")
    assert list_response.status_code == 200

    bookings = list_response.json()                 # [{"bookingid": 2}, {"bookingid": 3}, ...]
    assert len(bookings) > 0                        # list isn't empty
    first_id = bookings[0]["bookingid"]             # 🎯 take the first one

    response = requests.get(
        f"{BASE_URL}/booking/{first_id}",
        headers={"Accept": "application/json"},
    )
    assert response.status_code == 200

def test_get_booking_not_found():
    response = requests.get(
        f"{BASE_URL}/booking/999999",  # assuming this ID does not exist
        headers={"Accept": "application/json"},
    )

    assert response.status_code == 404

def test_create_booking():
    new_booking = {
        "firstname": "John",
        "lastname": "Tester",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2026-12-20", "checkout": "2026-12-22"},
        "additionalneeds": "Breakfast",
    }

    response = requests.post(
        f"{BASE_URL}/booking",
        json=new_booking,                          # 📦 send the body as JSON
        headers={"Accept": "application/json"},
    )

    assert response.status_code == 200
    body = response.json()
    print(body)

    assert "bookingid" in body                     # 🆔 server gave it an ID
    assert body["booking"]["firstname"] == "John"  # ✅ saved what we sent


def test_update_booking(token, booking_id):
    updated = {
        "firstname": "Jane",                       # ✏️ changed
        "lastname": "Tester",
        "totalprice": 300,                         # ✏️ changed
        "depositpaid": False,
        "bookingdates": {"checkin": "2026-12-20", "checkout": "2026-12-22"},
        "additionalneeds": "Dinner",
    }

    response = requests.put(
        f"{BASE_URL}/booking/{booking_id}",
        json=updated,
        headers={"Accept": "application/json", "Cookie": f"token={token}"},   # 🎟️ show the wristband
    )

    assert response.status_code == 200
    assert response.json()["firstname"] == "Jane"
    assert response.json()["totalprice"] == 300


def test_delete_booking(token, booking_id):
    response = requests.delete(
        f"{BASE_URL}/booking/{booking_id}",
        headers={"Cookie": f"token={token}"},     # 🎟️ wristband needed
    )
    assert response.status_code == 201            # 😅 yes, 201, this API's quirk

    # ✅ double-check: is it really gone?
    check = requests.get(f"{BASE_URL}/booking/{booking_id}")
    assert check.status_code == 404