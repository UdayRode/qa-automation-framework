import os
from dotenv import load_dotenv
from models.booking import Booking, CreatedBooking

load_dotenv()


def test_get_token(client):
    response = client.get_token(os.getenv("BOOKER_USERNAME"), os.getenv("BOOKER_PASSWORD"))

    assert response.status_code == 200
    token = response.json()["token"]
    print(f"\n🎟️ Token: {token}")
    assert len(token) > 0


# def test_get_booking(client):
#     response = client.get_booking(2)

#     assert response.status_code == 200
#     booking = response.json()                       # 📦 turn the reply into a Python dict
#     print(booking)

#     # assert "firstname" in booking                   # field exists?
#     # assert isinstance(booking["totalprice"], int)   # price is a number?
#     # assert "checkin" in booking["bookingdates"]     # nested field exists?
#     Booking.model_validate(booking)   # ✅ checks ALL fields + types at once

def test_get_booking(client, booking_id):
    response = client.get_booking(booking_id)

    assert response.status_code == 200
    booking = Booking.model_validate(response.json())   # ✅ shape and types
    assert booking.firstname == "John"                  # ✅ the exact value we created
    assert booking.totalprice == 150


def test_get_first_booking_from_list(client):
    list_response = client.get_booking_ids()
    assert list_response.status_code == 200

    bookings = list_response.json()
    assert len(bookings) > 0                        # list isn't empty
    first_id = bookings[0]["bookingid"]             # 🎯 take the first one

    response = client.get_booking(first_id)
    assert response.status_code == 200


def test_get_booking_not_found(client):
    response = client.get_booking(999999999)        # an ID that doesn't exist
    assert response.status_code == 404


def test_create_booking(client,token):
    new_booking = {
        "firstname": "John",
        "lastname": "Tester",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2026-12-20", "checkout": "2026-12-22"},
        "additionalneeds": "Breakfast",
    }

    response = client.create_booking(new_booking)

    assert response.status_code == 200
    body = response.json()
    print(body)

    CreatedBooking.model_validate(body)  # ✅ checks ALL fields + types at once
    assert body["booking"] == new_booking
    client.delete_booking(body["bookingid"], token)  # 🧹 add this last line


def test_update_booking(client, token, booking_id):
    updated = {
        "firstname": "Jane",                        # ✏️ changed
        "lastname": "Tester",
        "totalprice": 300,                          # ✏️ changed
        "depositpaid": False,
        "bookingdates": {"checkin": "2026-12-20", "checkout": "2026-12-22"},
        "additionalneeds": "Dinner",
    }

    response = client.update_booking(booking_id, updated, token)

    assert response.status_code == 200
    assert response.json()["firstname"] == "Jane"
    assert response.json()["totalprice"] == 300


def test_delete_booking(client, token, booking_id):
    response = client.delete_booking(booking_id, token)
    assert response.status_code == 201             # 😅 this API's quirk

    check = client.get_booking(booking_id)          # ✅ double-check it's gone
    assert check.status_code == 404