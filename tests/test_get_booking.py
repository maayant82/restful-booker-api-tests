"""Tests for GetBooking: GET /booking/{id}"""

from datetime import datetime

import pytest


def assert_date_format(value):
    """Check that the value is text holding a real date, as YYYY-MM-DD."""
    assert isinstance(value, str)
    # strptime raises an error if this is not a valid date. Converting back and
    # comparing also rejects dates without leading zeros, such as 2027-3-1.
    assert datetime.strptime(value, "%Y-%m-%d").strftime("%Y-%m-%d") == value


# Scenario 1
def test_get_existing_booking_returns_200(client, created_booking):
    response = client.get_booking(created_booking)

    assert response.status_code == 200


# Scenario 2
def test_get_booking_returns_the_details_we_sent(client, created_booking, booking_data):
    response = client.get_booking(created_booking)

    assert response.status_code == 200
    booking = response.json()
    assert booking["firstname"] == booking_data["firstname"]
    assert booking["lastname"] == booking_data["lastname"]
    assert booking["totalprice"] == booking_data["totalprice"]
    assert booking["depositpaid"] == booking_data["depositpaid"]
    assert booking["bookingdates"]["checkin"] == booking_data["bookingdates"]["checkin"]
    assert booking["bookingdates"]["checkout"] == booking_data["bookingdates"]["checkout"]
    assert booking["additionalneeds"] == booking_data["additionalneeds"]


# Scenario 3
def test_get_booking_has_correct_structure(client, created_booking):
    response = client.get_booking(created_booking)

    assert response.status_code == 200
    booking = response.json()
    # A missing field fails the test with a KeyError that names the field.
    assert isinstance(booking["firstname"], str)
    assert isinstance(booking["lastname"], str)
    # type() and not isinstance(): in Python, True also counts as an int.
    assert type(booking["totalprice"]) in (int, float)
    assert isinstance(booking["depositpaid"], bool)
    assert_date_format(booking["bookingdates"]["checkin"])
    assert_date_format(booking["bookingdates"]["checkout"])
    assert isinstance(booking["additionalneeds"], str)


# Scenario 4
def test_get_non_existing_booking_returns_404(client):
    response = client.get_booking(99999)

    assert response.status_code == 404


# Scenario 5
def test_get_booking_with_invalid_id_returns_404(client):
    response = client.get_booking("abc")

    assert response.status_code == 404


# Scenario 6
def test_get_deleted_booking_returns_404(client, token, booking_data):
    # This test creates its own booking, so it does not affect the other tests.
    create_response = client.create_booking(booking_data)
    assert create_response.status_code == 200
    booking_id = create_response.json()["bookingid"]

    delete_response = client.delete_booking(booking_id, token)
    assert delete_response.status_code == 201  # Documented success code for delete.

    response = client.get_booking(booking_id)
    assert response.status_code == 404


# Scenario 7
# We ask for plain text, a format that the server does not support.
# strict=True: if the site fixes the bug, the run fails and reminds us to
# remove the xfail mark. raises=AssertionError: other errors, such as a network
# problem, are still reported as real failures.
@pytest.mark.xfail(
    reason="Known bug: the site returns 418 instead of 406",
    strict=True,
    raises=AssertionError,
)
def test_get_booking_with_unsupported_format_returns_406(client, created_booking):
    response = client.get_booking(created_booking, accept="text/plain")

    assert response.status_code == 406
