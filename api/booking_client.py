"""API client for Restful Booker.

This file only knows how to SEND requests. It does not check the results:
every method returns the raw response, and the tests decide what is correct.
"""

import requests

BASE_URL = "https://restful-booker.herokuapp.com"
TIMEOUT_SECONDS = 30  # The demo site can be slow to wake up.


class BookingClient:
    def __init__(self, base_url=BASE_URL):
        self.base_url = base_url

    def create_token(self, username, password):
        """POST /auth - get a token, which is needed for deleting a booking."""
        return requests.post(
            f"{self.base_url}/auth",
            json={"username": username, "password": password},
            timeout=TIMEOUT_SECONDS,
        )

    def create_booking(self, booking):
        """POST /booking - create a new booking from a dictionary."""
        return requests.post(
            f"{self.base_url}/booking",
            json=booking,
            headers={"Accept": "application/json"},
            timeout=TIMEOUT_SECONDS,
        )

    def get_booking(self, booking_id, accept="application/json"):
        """GET /booking/{id} - read one booking.

        accept is the response format we ask for, sent in the Accept header.
        """
        return requests.get(
            f"{self.base_url}/booking/{booking_id}",
            headers={"Accept": accept},
            timeout=TIMEOUT_SECONDS,
        )

    def delete_booking(self, booking_id, token):
        """DELETE /booking/{id} - delete a booking. The token goes in a cookie."""
        return requests.delete(
            f"{self.base_url}/booking/{booking_id}",
            cookies={"token": token},
            timeout=TIMEOUT_SECONDS,
        )
