from api_client import fetch_users
from services import normalize_users, filter_users
from storage import save_json


def main():
    print("=== WELCOME TO CAMPUS INFORMATION EXPLORER! ===")

    # fetch users and handle API connection failures
    try:
        raw_records = fetch_users()
    except RuntimeError as error:
        print("Unable to retrieve user information.")
        print(error)
        return

    users = normalize_users(raw_records)

    # Search input
    search_info = input("Enter a name to search (press ENTER to show all): ")
    city = input("Enter a city to search (press ENTER to show all): ")

    # Filter users & no records message
    matching_users = filter_users(users, search_info, city)
    if not matching_users:
        print("=" * 40)
        print("No matching records found. Please try another name or city.")
        print("Matched records: 0")
        return

    # Display matching records
    for user in matching_users:
        print("~" * 40)
        print("ID:", user["id"])
        print("Name:", user["name"])
        print("Email:", user["email"])
        print("City:", user["city"])
        print("Company:", user["company"])
        print("~" * 40)

    print("Matched records:", len(matching_users))
    export_choice = input("Do you want to export the matching records? (y/n): ")

    if export_choice.strip().lower() == "y":
        try:
            save_json(matching_users, "output/matching_users.json")
            print("Records successfully exported to output/matching_users.json!")
        except OSError as error:
            print("Unable to export records. Please check the output path.")
            print(error)

    elif export_choice.strip().lower() == "n":
        print("Export denied.")

    else:
        print("Invalid choice. Please enter y or n only.")

if __name__ == "__main__":
    main()