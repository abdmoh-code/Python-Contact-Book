import json
import os

FILE_PATH = os.path.join(os.path.dirname(__file__), "contacts.json")

def load_contacts():
    
    try:
        with open(FILE_PATH, "r") as file:
            contacts = json.load(file)
    except FileNotFoundError:
        print("File not found, starting with a new file.")
        contacts = []
    except json.JSONDecodeError:
        print("File corrupted, starting with a new file.")
        contacts = []

    return contacts

def save_contacts(contacts):
    with open(FILE_PATH, "w") as file:
        json.dump(contacts, file, indent=4)

def show_contacts(contacts):
    if not contacts:
        print("No contacts were added.")
        return
    
    print("\nContacts:")
    for i,contact in enumerate(contacts, start=1):
        print(f"{i}. {contact['name']} | {contact['phone']} | {contact['email']}")

def add_contact(contacts):
    name = input("Enter contact name: ").strip()
    if not name:
        print("Contact name cannot be empty.")
        return
    phone = input("Enter contact phone number: ")
    if not phone:
        print("Contact phone number cannot be empty.")
        return
    if not phone.isdigit():
        print("Contact phone number must be a digit.")
        return
    email = input("Enter contact email: ")
    if not email:
        print("Contact email cannot be empty.")
        return
    
    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }
    
    contacts.append(contact)
    print(f"{contact['name']} was added successfully.")


def edit_contact(contacts):
    if not contacts:
        print("No contacts to edit.")
        return
    
    show_contacts(contacts)
    choice = input("Choose contact to edit: ").strip()
    if not choice.isdigit():
        print("Invalid input.")
        return

    index = int(choice) - 1
    if index < 0 or index >= len(contacts):
        print("Choice out of range.")
        return
    
    new_name = input(f"Enter new name for {contacts[index]["name"]}(Enter to keep old name): ").strip()
    new_phone = input(f"Enter new phone number for {contacts[index]["phone"]}(Enter to keep old phone number): ").strip()
    new_email = input(f"Enter new email for {contacts[index]["email"]}(Enter to keep old email): ").strip()
    
    #Validation first, to prevent partial update
    if new_phone and not new_phone.isdigit():
        print("Phone number must contain only digits.")
   
    #Update after validation
    if new_name:
        contacts[index]["name"] = new_name

    if new_email:
        contacts[index]["email"] = new_email    

    if new_phone:
        contacts[index]["phone"] = new_phone

    print("Contact updated successfully.")
    return

def delete_contact(contacts):
    if not contacts:
        print("No contacts to delete.")
        return
    
    show_contacts(contacts)
    choice = input("Enter contact number to delete: ")
    if not choice:
        print("Invalid input.")

    if not choice.isdigit():
        print("Choice must be a digit.")

    index = int(choice) - 1
    if index < 0 or index >= len(contacts):
        print("Choice out of range.")
        return
    
    delete_confirmation = input(f"Are you sure you want to delete contact '{contacts[index]['name']}'? (y/n): ").strip().lower()
    if delete_confirmation == "y":
        deleted = contacts.pop(index)
        print(f"Contact '{deleted['name']}' deleted successfully.")

    else:
        print("Deletion cancelled.")
        

def show_menu():
    
    contacts = load_contacts()
    while True:
        
        print("\nContact book menu: ")
        print("1. Show Contacts")
        print("2. Add Contact")
        print("3. Edit Contact")
        print("4. Delete Contact")
        print("5. Save and Exit")

        choice = input("Choose and option (1-5): ").strip()

        if not choice.isdigit():
            print("Invalid input.")
            continue

        if choice not in ("1", "2", "3", "4", "5"):
            print("Out of range, please choose (1-5).")
            continue

        if choice == "1":
            show_contacts(contacts)

        elif choice == "2":
            add_contact(contacts)

        elif choice == "3":
            edit_contact(contacts)

        elif choice == "4":
            delete_contact(contacts) 
        
        elif choice == "5":
            save_contacts(contacts)
            print("Saving and exiting...")
            break


show_menu()