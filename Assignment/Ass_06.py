# Assignment - Contact Book
contacts = {}

while True:
    print("\n1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ").title()
        phone = input("Enter phone: ")
        email = input("Enter email: ")

        contacts[name] = {
            "phone": phone,
            "email": email
        }

        print("Contact added successfully.")

    elif choice == "2":
        if not contacts:
            print("No contacts found.")
        else:
            for name, info in contacts.items():
                print(f"Name: {name}, Phone: {info['phone']}, Email: {info['email']}")

    elif choice == "3":
        search_name = input("Enter name to search: ").title()

        if search_name in contacts:
            print(f"Name: {search_name}")
            print(f"Phone: {contacts[search_name]['phone']}")
            print(f"Email: {contacts[search_name]['email']}")
        else:
            print("Contact not found.")

    elif choice == "4":
        print("Exiting Contact Book.")
        break

    else:
        print("Invalid choice.")

print("Day 06 completed successfully!")