import requests

BASE_URL = "https://restful-booker.herokuapp.com"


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
        f"{BASE_URL}/booking/999",
        headers={"Accept": "application/json"},
    )

    assert response.status_code == 404