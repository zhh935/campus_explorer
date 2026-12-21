def normalize_users(raw_records):
    normalized = []

    for record in raw_records:
        name = record.get("name", "Unknown")

        address = record.get("address")

        if not isinstance(address, dict):
            address = {}

        city = address.get("city") or "Unknown"

        user_id = record.get("id")
        email = record.get("email", "Unknown")

        company = record.get("company")

        if not isinstance(company, dict):
            company = {}

        company_name = company.get("name") or "Unknown"
        user = {
            "id": user_id,
            "name": name,
            "email": email,
            "city": city,
            "company": company_name
        }

        normalized.append(user)

    return normalized

#filtering
def filter_users(users, search_text, city):
    search_text = search_text.strip().casefold()
    city = city.strip().casefold()

    filtered = []

    for user in users:
        name_match = search_text in user["name"].casefold()
        city_match = city in user["city"].casefold()

        if name_match and city_match:
            filtered.append(user)

    return filtered