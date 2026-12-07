from datetime import date
from pydantic import BaseModel


class BookingDates(BaseModel):
    checkin: date                     # 📅 must be a real date
    checkout: date


class Booking(BaseModel):
    firstname: str                    # 🔤 must be text
    lastname: str
    totalprice: int                   # 🔢 must be a whole number
    depositpaid: bool                 # ✅ must be True/False
    bookingdates: BookingDates        # 📦 a box inside a box
    additionalneeds: str | None = None   # ❓ optional: may be missing

class CreatedBooking(BaseModel):
    bookingid: int          # 🆔 the new ID (a number)
    booking: Booking        # 📦 the booking details (uses the Booking template above)