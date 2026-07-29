import csv
from datetime import datetime

FILE_NAME = "data/prospects.csv"

FIELDS = [
    "company_name",
    "contact_name",
    "phone",
    "email",
    "follow_up_date",
    "status",
    "notes"
]

STATUS_OPTIONS = [
    "New",
    "Contacted",
    "Follow Up Needed",
    "Meeting Scheduled",
    "Closed"
]


def load_prospects():
    """Load prospect records from the CSV file."""
    prospects = []

    try:
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                prospects.append(row)

    except FileNotFoundError:
        print("No prospect file was found. A new file will be created.")

    except OSError:
        print("The prospect file could not be opened.")

    return prospects


def save_prospects(prospects):
    """Save all prospect records to the CSV file."""
    try:
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(prospects)

    except OSError:
        print("The prospect file could not be saved.")


def display_menu():
    """Display the main application menu."""
    print("\nSales Prospect Tracker")
    print("1. Add Prospect")
    print("2. View Prospects")
    print("3. Search Prospects")
    print("4. Update Prospect")
    print("5. Delete Prospect")
    print("6. View Follow Ups")
    print("7. Exit")


def validate_phone(phone):
    """Return True when a phone number contains at least 10 digits."""
    if phone == "":
        return True

    digits = ""

    for character in phone:
        if character.isdigit():
            digits += character

    return len(digits) >= 10


def validate_email(email):
    """Return True when an email has a basic valid format."""
    if email == "":
        return True

    if "@" not in email:
        return False

    at_position = email.find("@")
    period_position = email.rfind(".")

    return at_position > 0 and period_position > at_position + 1


def validate_date(date_text):
    """Return True when a date uses MM/DD/YYYY format."""
    if date_text == "":
        return True

    try:
        datetime.strptime(date_text, "%m/%d/%Y")
        return True

    except ValueError:
        return False


def select_status(current_status=""):
    """Display status options and return the selected status."""
    print("\nStatus Options")

    for index in range(len(STATUS_OPTIONS)):
        print(f"{index + 1}. {STATUS_OPTIONS[index]}")

    if current_status != "":
        print(f"Current status: {current_status}")
        print("Press Enter to keep the current status.")

    while True:
        choice = input("Select status: ")

        if choice == "" and current_status != "":
            return current_status

        try:
            status_number = int(choice)

            if 1 <= status_number <= len(STATUS_OPTIONS):
                return STATUS_OPTIONS[status_number - 1]

            print("Select a number from the status list.")

        except ValueError:
            print("Please enter a valid number.")


def duplicate_exists(prospects, company_name, contact_name):
    """Check whether the same company and contact already exist."""
    for prospect in prospects:
        saved_company = prospect["company_name"].lower()
        saved_contact = prospect["contact_name"].lower()

        if (
            company_name.lower() == saved_company
            and contact_name.lower() == saved_contact
        ):
            return True

    return False


def display_prospect(prospect, record_number=None):
    """Display one prospect record."""
    if record_number is not None:
        print(f"\nRecord Number: {record_number}")
    else:
        print("\nProspect Record")

    print(f"Company: {prospect['company_name']}")
    print(f"Contact: {prospect['contact_name']}")
    print(f"Phone: {prospect['phone']}")
    print(f"Email: {prospect['email']}")
    print(f"Follow Up Date: {prospect['follow_up_date']}")
    print(f"Status: {prospect['status']}")
    print(f"Notes: {prospect['notes']}")


def add_prospect(prospects):
    """Collect and save a new prospect record."""
    print("\nAdd Prospect")

    company_name = input("Company name: ").strip()
    contact_name = input("Contact name: ").strip()

    if company_name == "" or contact_name == "":
        print("Company and contact name are required.")
        return

    if duplicate_exists(prospects, company_name, contact_name):
        print("A prospect with this company and contact already exists.")
        return

    phone = input("Phone number: ").strip()

    while not validate_phone(phone):
        print("Phone number must contain at least 10 digits.")
        phone = input("Phone number: ").strip()

    email = input("Email address: ").strip()

    while not validate_email(email):
        print("Enter a valid email address.")
        email = input("Email address: ").strip()

    follow_up_date = input("Follow up date MM/DD/YYYY: ").strip()

    while not validate_date(follow_up_date):
        print("Enter a real date using MM/DD/YYYY.")
        follow_up_date = input("Follow up date MM/DD/YYYY: ").strip()

    status = select_status()
    notes = input("Notes: ").strip()

    prospect = {
        "company_name": company_name,
        "contact_name": contact_name,
        "phone": phone,
        "email": email,
        "follow_up_date": follow_up_date,
        "status": status,
        "notes": notes
    }

    prospects.append(prospect)
    save_prospects(prospects)

    print("Prospect added successfully.")


def view_prospects(prospects):
    """Display all saved prospect records."""
    print("\nProspect List")

    if len(prospects) == 0:
        print("No prospects found.")
        return

    for index in range(len(prospects)):
        display_prospect(prospects[index], index + 1)


def search_prospects(prospects):
    """Search prospects by company name or contact name."""
    if len(prospects) == 0:
        print("\nNo prospects are available to search.")
        return

    search_term = input(
        "\nEnter company or contact name: "
    ).strip().lower()

    if search_term == "":
        print("A search term is required.")
        return

    found = False

    for index in range(len(prospects)):
        prospect = prospects[index]
        company_name = prospect["company_name"].lower()
        contact_name = prospect["contact_name"].lower()

        if search_term in company_name or search_term in contact_name:
            display_prospect(prospect, index + 1)
            found = True

    if not found:
        print("No matching prospects found.")


def update_prospect(prospects):
    """Allow the user to update an existing prospect."""
    view_prospects(prospects)

    if len(prospects) == 0:
        return

    try:
        record_number = int(
            input("\nEnter record number to update: ")
        )

        if record_number < 1 or record_number > len(prospects):
            print("Invalid record number.")
            return

        prospect = prospects[record_number - 1]

        print("\nPress Enter to keep the current value.")

        company_name = input(
            f"Company name [{prospect['company_name']}]: "
        ).strip()

        if company_name != "":
            prospect["company_name"] = company_name

        contact_name = input(
            f"Contact name [{prospect['contact_name']}]: "
        ).strip()

        if contact_name != "":
            prospect["contact_name"] = contact_name

        phone = input(
            f"Phone number [{prospect['phone']}]: "
        ).strip()

        if phone != "":
            if validate_phone(phone):
                prospect["phone"] = phone
            else:
                print("Invalid phone number. Existing phone was kept.")

        email = input(
            f"Email address [{prospect['email']}]: "
        ).strip()

        if email != "":
            if validate_email(email):
                prospect["email"] = email
            else:
                print("Invalid email address. Existing email was kept.")

        follow_up_date = input(
            f"Follow up date [{prospect['follow_up_date']}]: "
        ).strip()

        if follow_up_date != "":
            if validate_date(follow_up_date):
                prospect["follow_up_date"] = follow_up_date
            else:
                print("Invalid date. Existing date was kept.")

        prospect["status"] = select_status(prospect["status"])

        notes = input(
            f"Notes [{prospect['notes']}]: "
        ).strip()

        if notes != "":
            prospect["notes"] = notes

        save_prospects(prospects)
        print("Prospect updated successfully.")

    except ValueError:
        print("Please enter a valid record number.")


def delete_prospect(prospects):
    """Delete a selected prospect after confirmation."""
    view_prospects(prospects)

    if len(prospects) == 0:
        return

    try:
        record_number = int(
            input("\nEnter record number to delete: ")
        )

        if record_number < 1 or record_number > len(prospects):
            print("Invalid record number.")
            return

        prospect = prospects[record_number - 1]

        print(
            f"You selected {prospect['company_name']} "
            f"and {prospect['contact_name']}."
        )

        confirm = input(
            "Enter Y to confirm deletion: "
        ).strip().upper()

        if confirm == "Y":
            prospects.pop(record_number - 1)
            save_prospects(prospects)
            print("Prospect deleted successfully.")
        else:
            print("Deletion canceled.")

    except ValueError:
        print("Please enter a valid record number.")


def view_follow_ups(prospects):
    """Display overdue, current, and upcoming follow ups."""
    today = datetime.today().date()
    follow_ups = []

    for prospect in prospects:
        date_text = prospect["follow_up_date"]
        status = prospect["status"]

        if date_text != "" and status != "Closed":
            try:
                follow_up_date = datetime.strptime(
                    date_text,
                    "%m/%d/%Y"
                ).date()

                follow_ups.append((follow_up_date, prospect))

            except ValueError:
                pass

    if len(follow_ups) == 0:
        print("\nNo active follow ups found.")
        return

    follow_ups.sort(key=lambda item: item[0])

    print("\nFollow Up Report")

    for follow_up_date, prospect in follow_ups:
        if follow_up_date < today:
            follow_up_type = "OVERDUE"
        elif follow_up_date == today:
            follow_up_type = "DUE TODAY"
        else:
            follow_up_type = "UPCOMING"

        print(f"\n{follow_up_type}")
        print(f"Company: {prospect['company_name']}")
        print(f"Contact: {prospect['contact_name']}")
        print(
            f"Follow Up Date: "
            f"{follow_up_date.strftime('%m/%d/%Y')}"
        )
        print(f"Status: {prospect['status']}")
        print(f"Notes: {prospect['notes']}")


def main():
    """Run the Sales Prospect Tracker application."""
    prospects = load_prospects()

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_prospect(prospects)

        elif choice == "2":
            view_prospects(prospects)

        elif choice == "3":
            search_prospects(prospects)

        elif choice == "4":
            update_prospect(prospects)

        elif choice == "5":
            delete_prospect(prospects)

        elif choice == "6":
            view_follow_ups(prospects)

        elif choice == "7":
            save_prospects(prospects)
            print("Prospects saved. Goodbye.")
            break

        else:
            print("Invalid menu choice. Enter a number from 1 through 7.")


main()