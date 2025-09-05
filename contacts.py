"""
TASK: Create a ContactBook class.

Requirements:
1. Store contacts in a dictionary (name → phone number).
2. Provide a method to add new contacts.
3. Provide a method to delete contacts.
4. Provide a method to search for a contact by name.
5. Provide a method to show all contacts.

Example Usage:
    book = ContactBook()
    book.add_contact("Alice", "08012345678")
    print(book.search_contact("Alice"))  # "08012345678"
"""
class ContactBook:

    def __init__(self):
        self.store = {}

    def add_contact(self,name,phone_number):
        if name in self.store:
            print("name already exist")
        else:
            self.store[name] = phone_number
    
    def delete_contact(self,name):
        if name in self.store:
            del self.store[name]
        else:
            print(f"{name} is not found")

    def search_contact(self,name):
        if name in self.store:
            return self.store.get(name,"phone number not found")
        else:
            print(f"not found")
        
    def show_contacts(self):
        for person,number in self.store.items():
            print(f"{person}:{number}")
    
book = ContactBook()
(book.add_contact("mayor",99999484840))
book.search_contact("mayor")
book.delete_contact("blaise")

book.show_contacts()
