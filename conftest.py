"""Shared fixtures: the setup and cleanup that the tests need.

pytest loads this file automatically. A test uses a fixture by writing its
name as a parameter, for example: def test_something(client, created_booking)
"""

import pytest

from api.booking_client import BookingClient

# Public demo credentials, published in the official API documentation.
USERNAME = "admin"
PASSWORD = "password123"


@pytest.fixture(scope="session")
def client():
    """One API client, shared by all the tests."""
    return BookingClient()


@pytest.fixture(scope="session")
def token(client):
    """A token created with CreateToken, used for deleting bookings."""
    response = client.create_token(USERNAME, PASSWORD)
    assert response.status_code == 200, f"CreateToken failed: {response.text}"
    # With wrong credentials the site returns 200 without a token.
    assert "token" in response.json(), f"No token received: {response.text}"
    return response.json()["token"]


@pytest.fixture(scope="session")
def booking_data():
    """The known details that we send when creating a booking."""
    return {
        "firstname": "Dana",
        "lastname": "Levi",
        "totalprice": 450,
        "depositpaid": True,
        "bookingdates": {"checkin": "2027-03-10", "checkout": "2027-03-15"},
        "additionalneeds": "Breakfast",
    }


@pytest.fixture(scope="session")
def created_booking(client, token, booking_data):
    """Create one booking before the tests, return its ID, delete it at the end."""
    response = client.create_booking(booking_data)
    assert response.status_code == 200, f"CreateBooking failed: {response.text}"
    booking_id = response.json()["bookingid"]

    yield booking_id  # The tests run here.

    client.delete_booking(booking_id, token)
