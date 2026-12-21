import json
from pathlib import Path
from services import normalize_users, filter_users

# load test users
def load_test_users():
    fixture_path = Path(__file__).parent / "fixtures" / "users.json"

    with fixture_path.open("r", encoding="utf-8") as file:
        raw_records = json.load(file)

    return normalize_users(raw_records)

# case-insensitive search
def test_case_insensitive_search():
    users = load_test_users()
    result = filter_users(users, "LEANNE", "")

    assert len(result) == 1
    assert result[0]["name"] == "Leanne Graham"


# no matching records
def test_no_matching_records():
    users = load_test_users()
    result = filter_users(users, "Rita", "")

    assert result == []


# missing address and city
def test_missing_address_city():
    raw_records = [
        {"id": 1, "name": "Test User"},
        {"id": 2, "name": "Test User 2", "address": {}}
    ]

    result = normalize_users(raw_records)

    assert result[0]["city"] == "Unknown"
    assert result[1]["city"] == "Unknown"