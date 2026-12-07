import requests


class BookingClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()                              # 🔗 one connection, reused
        self.session.headers.update({"Accept": "application/json"})   # 📝 header set ONCE for all calls

    def get_token(self, username, password):
        return self.session.post(f"{self.base_url}/auth",
                                 json={"username": username, "password": password})

    def get_booking_ids(self):
        return self.session.get(f"{self.base_url}/booking")

    def get_booking(self, booking_id):
        return self.session.get(f"{self.base_url}/booking/{booking_id}")

    def create_booking(self, data):
        return self.session.post(f"{self.base_url}/booking", json=data)

    def update_booking(self, booking_id, data, token):
        return self.session.put(f"{self.base_url}/booking/{booking_id}", json=data,
                                headers={"Cookie": f"token={token}"})

    def delete_booking(self, booking_id, token):
        return self.session.delete(f"{self.base_url}/booking/{booking_id}",
                                   headers={"Cookie": f"token={token}"})