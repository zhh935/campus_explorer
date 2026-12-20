
import requests

API_URL = "https://jsonplaceholder.typicode.com/users"


def fetch_users():
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
    except requests.RequestException as error:
        raise RuntimeError(f"Could not fetch users: {error}") from error

    try:
        records = response.json()
    except ValueError as error:
        raise RuntimeError("The API returned invalid JSON.") from error

    if not isinstance(records, list):
        raise RuntimeError("Unexpected API response format.")

    return records
