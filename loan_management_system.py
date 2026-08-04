"""
Loan Application Management System
Student: Elvis Kipkoech
Course: Computer Science

A simple Python program for recording and managing loan applications.
"""

applications = []


def add_application():
    print("\n--- NEW LOAN APPLICATION ---")

    customer_id = input("Enter Customer ID: ")
    full_name = input("Enter Full Name: ")
    id_number = input("Enter ID Number: ")
    phone = input("Enter Phone Number: ")

    try:
        loan_amount = float(input("Enter Loan Amount (KSh): "))
    except ValueError:
        print("Invalid loan amount.")
        return

    purpose = input("Enter Loan Purpose: ")

    application = {
        "customer_id": customer_id,
        "full_name": full_name,
        "id_number": id_number,
        "phone": phone,
        "loan_amount": loan_amount,
        "purpose": purpose,
        "status": "Pending"
    }

    applications.append(application)
    print("Loan application submitted successfully.")


def view_applications():
    print("\n--- ALL LOAN APPLICATIONS ---")

    if not applications:
        print("No loan applications found.")
        return

    for number, application in enumerate(applications, start=1):
        print(f"\nApplication {number}")
        print(f"Customer ID: {application['customer_id']}")
        print(f"Full Name: {application['full_name']}")
        print(f"ID Number: {application['id_number']}")
        print(f"Phone: {application['phone']}")
        print(f"Loan Amount: KSh {application['loan_amount']:,.2f}")
        print(f"Purpose: {application['purpose']}")
        print(f"Status: {application['status']}")


def search_application():
    print("\n--- SEARCH APPLICATION ---")
    customer_id = input("Enter Customer ID: ")

    for application in applications:
        if application["customer_id"] == customer_id:
            print("\nApplication Found")
            print(f"Customer ID: {application['customer_id']}")
            print(f"Full Name: {application['full_name']}")
            print(f"ID Number: {application['id_number']}")
            print(f"Phone: {application['phone']}")
            print(f"Loan Amount: KSh {application['loan_amount']:,.2f}")
            print(f"Purpose: {application['purpose']}")
            print(f"Status: {application['status']}")
            return

    print("No application found.")


def update_status():
    print("\n--- UPDATE LOAN STATUS ---")
    customer_id = input("Enter Customer ID: ")

    for application in applications:
        if application["customer_id"] == customer_id:
            print("\n1. Approve")
            print("2. Reject")
            print("3. Keep Pending")

            choice = input("Choose an option: ")

            if choice == "1":
                application["status"] = "Approved"
            elif choice == "2":
                application["status"] = "Rejected"
            elif choice == "3":
                application["status"] = "Pending"
            else:
                print("Invalid choice.")
                return

            print("Loan status updated successfully.")
            return

    print("No application found.")


def display_menu():
    print("\n======================================")
    print("     LOAN APPLICATION MANAGEMENT")
    print("======================================")
    print("1. Apply for Loan")
    print("2. View Applications")
    print("3. Search Application")
    print("4. Update Loan Status")
    print("5. Exit")
    print("======================================")


def main():
    while True:
        display_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            add_application()
        elif choice == "2":
            view_applications()
        elif choice == "3":
            search_application()
        elif choice == "4":
            update_status()
        elif choice == "5":
            print("Thank you for using the Loan Application Management System.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
