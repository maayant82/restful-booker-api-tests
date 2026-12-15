# Restful Booker API Tests

Automated API tests for [Restful Booker](https://restful-booker.herokuapp.com), a demo hotel booking API, written with Python, requests and pytest.

API documentation: https://restful-booker.herokuapp.com/apidoc/index.html

## Project structure

```
api/booking_client.py      API client: sends the requests
tests/test_get_booking.py  The GetBooking tests
conftest.py                Shared setup: token, test data, new booking, cleanup
pytest.ini                 pytest settings
requirements.txt           Python packages to install
```

## Setup (macOS / Linux)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the tests

```bash
pytest -v
```

Show the reason for expected failures:

```bash
pytest -v -rx
```

## Test data

The tests do not rely on existing bookings. A new booking with known details is created at the start of the run and deleted at the end. The token needed for deleting is created with CreateToken, using the public demo credentials from the API documentation.

## Test scenarios (GetBooking)

| # | Scenario | Expected result |
|---|----------|-----------------|
| 1 | Get a booking we created | 200 |
| 2 | Get a booking we created: content | All details match what we sent |
| 3 | Get a booking we created: structure | All fields exist, with the correct types and date format |
| 4 | Get a booking that does not exist (99999) | 404 |
| 5 | Get a booking with an invalid ID (abc) | 404 |
| 6 | Get a deleted booking | 404 |
| 7 | Get a booking in an unsupported format (`Accept: text/plain`) | 406 (known bug, see below) |

## Known bug

Scenario 7 expects 406, but the site returns 418 (I'm a Teapot). The test is marked `xfail` (expected failure), so it shows as `XFAIL` and does not fail the run. If the site starts returning 406, the run will fail as a reminder to remove the mark.
