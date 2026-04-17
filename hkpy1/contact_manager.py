import json
import csv
import os
from typing import List, Optional
from models import Contact

class ContactManager:
    def __init__(self, filepath="contacts.json"):
        self.filepath = filepath
        self.contacts: List[Contact] = []
        self.load_data()

    def load_data(self):
        """Loads contacts from the JSON file."""
        try:
            if os.path.exists(self.filepath):
                with open(self.filepath, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.contacts = [Contact.from_dict(c) for c in data]
        except (json.JSONDecodeError, IOError) as e:
            print(f"Warning: Could not load data from {self.filepath}. Starting with an empty contact list. Error: {e}")
            self.contacts = []

    def save_data(self):
        """Saves current contacts to the JSON file."""
        try:
            with open(self.filepath, 'w', encoding='utf-8') as f:
                json.dump([c.to_dict() for c in self.contacts], f, indent=4)
        except IOError as e:
            print(f"Error: Could not save data to {self.filepath}. Error: {e}")

    def add_contact(self, contact: Contact):
        self.contacts.append(contact)
        self.save_data()

    def get_contacts(self, sort_by="name", reverse=False, page=1, page_size=10):
        """Returns a paginated and sorted list of contacts."""
        # Sorting
        if sort_by == 'name':
            sorted_contacts = sorted(self.contacts, key=lambda c: c.name.lower(), reverse=reverse)
        elif sort_by == 'recent':
            # assumes chronological addition
            sorted_contacts = list(self.contacts)
            sorted_contacts.reverse()
            if reverse:
                sorted_contacts.reverse()
        else:
            sorted_contacts = self.contacts

        # Pagination
        start_idx = (page - 1) * page_size
        end_idx = start_idx + page_size
        return sorted_contacts[start_idx:end_idx], len(self.contacts)

    def search_contacts(self, query: str, field="name") -> List[Contact]:
        query = query.lower().strip()
        results = []
        for contact in self.contacts:
            val = getattr(contact, field, "").lower()
            if query in val:
                results.append(contact)
        return results

    def filter_contacts(self, query: str, field="city") -> List[Contact]:
        """Case-insensitive partial match for filtering (city/company)."""
        query = query.lower().strip()
        results = []
        for contact in self.contacts:
            val = getattr(contact, field, "").lower()
            if query in val:
                results.append(contact)
        return results

    def find_by_id(self, contact_id: str) -> Optional[Contact]:
        for contact in self.contacts:
            if contact.id == contact_id:
                return contact
        return None

    def find_by_name(self, name: str) -> List[Contact]:
        name_lower = name.lower()
        return [c for c in self.contacts if c.name.lower() == name_lower]

    def update_contact(self, contact_id: str, updated_fields: dict):
        contact = self.find_by_id(contact_id)
        if not contact:
            raise ValueError(f"Contact with ID {contact_id} not found.")

        for key, value in updated_fields.items():
            if hasattr(contact, key):
                setattr(contact, key, value)
        self.save_data()

    def delete_contact(self, contact_id: str) -> bool:
        initial_length = len(self.contacts)
        self.contacts = [c for c in self.contacts if c.id != contact_id]
        if len(self.contacts) < initial_length:
            self.save_data()
            return True
        return False
        
    def toggle_favorite(self, contact_id: str) -> bool:
        contact = self.find_by_id(contact_id)
        if contact:
            contact.is_favorite = not contact.is_favorite
            self.save_data()
            return True
        return False

    def export_to_csv(self, filepath="contacts.csv"):
        try:
            with open(filepath, 'w', newline='', encoding='utf-8') as f:
                if not self.contacts:
                    print("No contacts to export.")
                    return
                headers = list(self.contacts[0].to_dict().keys())
                writer = csv.DictWriter(f, fieldnames=headers)
                writer.writeheader()
                for contact in self.contacts:
                    writer.writerow(contact.to_dict())
            print(f"Successfully exported {len(self.contacts)} contacts to {filepath}")
        except IOError as e:
            print(f"Error exporting to CSV: {e}")

    def import_from_csv(self, filepath="contacts.csv"):
        try:
            if not os.path.exists(filepath):
                print(f"File {filepath} not found.")
                return
            with open(filepath, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                count = 0
                for row in reader:
                    # Handle boolean conversion
                    if 'is_favorite' in row:
                        row['is_favorite'] = row['is_favorite'].lower() == 'true'
                    contact = Contact.from_dict(row)
                    self.contacts.append(contact)
                    count += 1
                self.save_data()
                print(f"Successfully imported {count} contacts from {filepath}")
        except Exception as e:
            print(f"Error importing from CSV: {e}")
