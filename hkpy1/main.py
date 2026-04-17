import sys
from models import Contact
from contact_manager import ContactManager
from utils import validate_required_field, validate_phone, validate_email

def print_menu():
    print("\n--- Command-Line Contact Management System ---")
    print("1. Add New Contact")
    print("2. View All Contacts")
    print("3. Search Contacts")
    print("4. Filter Contacts")
    print("5. Update Contact")
    print("6. Delete Contact")
    print("7. Export to CSV")
    print("8. Import from CSV")
    print("9. Exit")
    print("----------------------------------------------")

def get_valid_input(prompt, validation_func, field_name=None):
    while True:
        try:
            val = input(prompt)
            if field_name:
                return validation_func(val, field_name)
            return validation_func(val)
        except ValueError as e:
            print(f"Error: {e}. Please try again.")

def display_contacts(contacts, total=None, page=1, page_size=10):
    if not contacts:
        print("\nNo contacts found.")
        return

    print(f"\n--- Contacts List (Page {page}) ---")
    print(f"{'ID':<38} | {'Name':<20} | {'Phone':<15} | {'Email':<25} | {'City':<15} | {'Company':<15} | {'★':<3}")
    print("-" * 145)
    for c in contacts:
        fav = '★' if c.is_favorite else ''
        print(f"{c.id:<38} | {c.name:<20} | {c.phone:<15} | {c.email:<25} | {c.city:<15} | {c.company:<15} | {fav:<3}")
    print("-" * 145)
    
    if total is not None:
        total_pages = (total + page_size - 1) // page_size
        print(f"Showing {len(contacts)} of {total} total contacts. (Page {page} of {total_pages})")

def add_contact_ui(manager):
    print("\n--- Add New Contact ---")
    name = get_valid_input("Enter Full Name: ", validate_required_field, "Name")
    phone = get_valid_input("Enter Phone Number: ", validate_phone)
    email = get_valid_input("Enter Email Address: ", validate_email)
    city = get_valid_input("Enter City: ", validate_required_field, "City")
    company = get_valid_input("Enter Company: ", validate_required_field, "Company")
    
    contact = Contact(name=name, phone=phone, email=email, city=city, company=company)
    manager.add_contact(contact)
    print("Contact added successfully!")

def view_contacts_ui(manager):
    page = 1
    page_size = 10
    sort_by = "name"
    
    while True:
        contacts_page, total = manager.get_contacts(sort_by=sort_by, page=page, page_size=page_size)
        display_contacts(contacts_page, total, page, page_size)
        
        print("\nOptions: [n]ext page, [p]rev page, sort by [r]ecent, sort by [a]lphabetical, [q]uit viewing")
        choice = input("Choose an option: ").lower().strip()
        
        if choice == 'n':
            if page * page_size < total:
                page += 1
            else:
                print("Already on the last page.")
        elif choice == 'p':
            if page > 1:
                page -= 1
            else:
                print("Already on the first page.")
        elif choice == 'r':
            sort_by = 'recent'
            page = 1
        elif choice == 'a':
            sort_by = 'name'
            page = 1
        elif choice == 'q':
            break
        else:
            print("Invalid choice.")

def search_contacts_ui(manager):
    print("\n--- Search Contacts ---")
    print("1. By Name")
    print("2. By Phone")
    print("3. By Email")
    choice = input("Enter choice (1-3): ").strip()
    
    fields = {'1': 'name', '2': 'phone', '3': 'email'}
    field = fields.get(choice)
    if not field:
        print("Invalid choice.")
        return
        
    query = input(f"Enter {field} to search: ")
    results = manager.search_contacts(query, field=field)
    display_contacts(results)

def filter_contacts_ui(manager):
    print("\n--- Filter Contacts ---")
    print("1. By City")
    print("2. By Company")
    choice = input("Enter choice (1-2): ").strip()
    
    fields = {'1': 'city', '2': 'company'}
    field = fields.get(choice)
    if not field:
        print("Invalid choice.")
        return
        
    query = input(f"Enter {field} to filter by: ")
    results = manager.filter_contacts(query, field=field)
    display_contacts(results)

def update_contact_ui(manager):
    print("\n--- Update Contact ---")
    contact_id = input("Enter the ID of the contact to update (or type 'cancel'): ").strip()
    if contact_id.lower() == 'cancel':
        return
        
    contact = manager.find_by_id(contact_id)
    if not contact:
        print("Contact not found.")
        return
        
    print("Leave field blank to keep current value.")
    name = input(f"Enter new Name [{contact.name}]: ").strip()
    phone = input(f"Enter new Phone [{contact.phone}]: ").strip()
    email = input(f"Enter new Email [{contact.email}]: ").strip()
    city = input(f"Enter new City [{contact.city}]: ").strip()
    company = input(f"Enter new Company [{contact.company}]: ").strip()

    updates = {}
    if name: 
        try: updates['name'] = validate_required_field(name, "Name")
        except ValueError as e: print(e)
    if phone: 
        try: updates['phone'] = validate_phone(phone)
        except ValueError as e: print(e)
    if email: 
        try: updates['email'] = validate_email(email)
        except ValueError as e: print(e)
    if city: 
        try: updates['city'] = validate_required_field(city, "City")
        except ValueError as e: print(e)
    if company: 
        try: updates['company'] = validate_required_field(company, "Company")
        except ValueError as e: print(e)
        
    if updates:
        try:
            manager.update_contact(contact_id, updates)
            print("Contact updated successfully!")
        except ValueError as e:
            print(f"Error: {e}")
    else:
        print("No changes made.")

def delete_contact_ui(manager):
    print("\n--- Delete Contact ---")
    print("1. Delete by ID")
    print("2. Delete by exact Name")
    choice = input("Enter choice (1-2): ").strip()
    
    if choice == '1':
        contact_id = input("Enter the ID of the contact to delete (or type 'cancel'): ").strip()
        if contact_id.lower() == 'cancel':
            return
            
        if manager.delete_contact(contact_id):
            print("Contact deleted successfully!")
        else:
            print("Contact not found.")
            
    elif choice == '2':
        name = input("Enter exact Name of the contact to delete: ").strip()
        contacts_to_delete = manager.find_by_name(name)
        if not contacts_to_delete:
            print("No contact found with that exact name.")
        elif len(contacts_to_delete) == 1:
            manager.delete_contact(contacts_to_delete[0].id)
            print("Contact deleted successfully!")
        else:
            print("Multiple contacts found with that name. Please use 'Delete by ID' and provide the specific ID.")
            display_contacts(contacts_to_delete)
    else:
        print("Invalid choice.")

def main():
    manager = ContactManager()
    
    while True:
        print_menu()
        choice = input("Enter your choice (1-9): ").strip()
        
        try:
            if choice == '1':
                add_contact_ui(manager)
            elif choice == '2':
                view_contacts_ui(manager)
            elif choice == '3':
                search_contacts_ui(manager)
            elif choice == '4':
                filter_contacts_ui(manager)
            elif choice == '5':
                update_contact_ui(manager)
            elif choice == '6':
                delete_contact_ui(manager)
            elif choice == '7':
                filepath = input("Enter export filepath [contacts.csv]: ").strip() or "contacts.csv"
                manager.export_to_csv(filepath)
            elif choice == '8':
                filepath = input("Enter import filepath [contacts.csv]: ").strip() or "contacts.csv"
                manager.import_from_csv(filepath)
            elif choice == '9':
                print("Exiting Contact Management System. Goodbye!")
                sys.exit(0)
            else:
                print("Invalid choice. Please enter a number between 1 and 9.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
