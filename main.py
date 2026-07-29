import csv

FILE_NAME = "prospects.csv"


def load_prospects():
    prospects = []

    try:
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                prospects.append(row)

    except FileNotFoundError:
        pass

    return prospects


def save_prospects(prospects):
    fields = [
        "company_name",
        "contact_name",
        "phone",
        "email",
        "follow_up_date",
        "status",
        "notes"
    ]

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(prospects)


def display_menu():
    print("\nSales Prospect Tracker")
    print("1. Add Prospect")
    print("2. View Prospects")
    print("3. Search Prospects")
    print("4. Delete Prospect")
    print("5. Exit")


def add_prospect(prospects):
    print("\nAdd Prospect")

    company_name = input("Company name: ")
    contact_name = input("Contact name: ")
    phone = input("Phone number: ")
    email = input("Email address: ")
    follow_up_date = input("Follow up date: ")
    status = input("Status: ")
    notes = input("Notes: ")

    if company_name == "" or contact_name == "":
        print("Company and contact name are required.")
        return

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

    print("Prospect added.")


def view_prospects(prospects):
    print("\nProspect List")

    if len(prospects) == 0:
        print("No prospects found.")
        return

    for index in range(len(prospects)):
        prospect = prospects[index]

        print(f"\nRecord Number: {index + 1}")
        print(f"Company: {prospect['company_name']}")
        print(f"Contact: {prospect['contact_name']}")
        print(f"Phone: {prospect['phone']}")
        print(f"Email: {prospect['email']}")
        print(f"Follow Up Date: {prospect['follow_up_date']}")
        print(f"Status: {prospect['status']}")
        print(f"Notes: {prospect['notes']}")


def search_prospects(prospects):
    search_term = input("\nEnter company or contact name: ").lower()
    found = False

    for prospect in prospects:
        company_name = prospect["company_name"].lower()
        contact_name = prospect["contact_name"].lower()

        if search_term in company_name or search_term in contact_name:
            print("\nMatch Found")
            print(f"Company: {prospect['company_name']}")
            print(f"Contact: {prospect['contact_name']}")
            print(f"Phone: {prospect['phone']}")
            print(f"Email: {prospect['email']}")
            print(f"Follow Up Date: {prospect['follow_up_date']}")
            print(f"Status: {prospect['status']}")
            print(f"Notes: {prospect['notes']}")

            found = True

    if found == False:
        print("No matching prospects found.")


def delete_prospect(prospects):
    view_prospects(prospects)

    if len(prospects) == 0:
        return

    try:
        record_number = int(input("\nEnter record number to delete: "))

        if record_number < 1 or record_number > len(prospects):
            print("Invalid record number.")
            return

        confirm = input("Enter Y to confirm deletion: ").upper()

        if confirm == "Y":
            prospects.pop(record_number - 1)
            save_prospects(prospects)
            print("Prospect deleted.")
        else:
            print("Deletion canceled.")

    except ValueError:
        print("Please enter a number.")


def main():
    prospects = load_prospects()

    while True:
        display_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            add_prospect(prospects)
        elif choice == "2":
            view_prospects(prospects)
        elif choice == "3":
            search_prospects(prospects)
        elif choice == "4":
            delete_prospect(prospects)
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid menu choice.")


main()
