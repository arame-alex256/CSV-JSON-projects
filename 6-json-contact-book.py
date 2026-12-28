import json
from pathlib import Path
from os import mkdir

# read the json file
input_dir = Path("data")
input_file = input_dir / "contacts.json"

contact_list = []

# Creates the dir and file if the file/folder doesn't exist
if Path.is_file(input_file) is False:
    mkdir(input_dir)
    with open(input_file, 'w', encoding="utf-8") as file:
        file.write("[]")

# Rewrite all Contacts
def save():
    with open (input_file, 'w', encoding="utf-8") as file:
        json.dump(contact_list, file, indent=4)

# Load all Contacts
def load_contacts():
    # If the JSON File is empty
    try:
        with open (input_file, 'r', encoding="utf-8") as file:
         # Load the JSON File as a dict
            contacts = json.load(file)

            contact_counter = 1
            # Loop through Contacts
            for contact in contacts:
                # Define Unique ID
                contact_id = contact_counter
                contact_counter += 1
                
                # Verify Name
                if not contact["name"]:
                    contact_name = "Unkown Name"
                if type(contact["name"]) != str:
                    contact_name = (str(contact["name"]) or "").strip()
                else:
                    contact_name = (contact["name"] or "").strip()
                
                # Verify Email
                if not contact["email"]:
                    contact_email = "Unkown@Email.com"
                if type(contact["email"]) != str:
                    contact_email = (str(contact["email"]) or "").strip()
                else:
                    contact_email = (contact["email"] or "").strip()
                
                # Verify Tags Lists
                if not contact["tags"] or type(contact["tags"]) != list:
                    contact_tags = ["Tag"]
                else:
                    contact_tags = contact["tags"]
                
                contact_list.append({
                    "id": contact_id,
                    "name": contact_name,
                    "email": contact_email,
                    "tags": contact_tags
                })

            # If there are no contacts
            if not contacts:
                contacts = "There Are No Contacts, Add One."
    # Handle a JSON file with white space
    except json.JSONDecodeError:
        with open(input_file, 'w', encoding="utf-8") as file:
            file.write("[]")
        contacts = "There Are No Contacts, Add One."
    
    save()
    return contact_list

# List all of the contacts
def list_contacts(contacts):
    for contact in contacts:
        print(f"\nContact Name: {contact["name"]}")
        print(f"Contact Email: {contact["email"]}")
        print(f"Tags: {", ".join(str(tag) for tag in contact["tags"])}")

# Main program
def main():
    contacts = load_contacts()
    
    # Run the program
    while True:
        print("\nWelcome to Contact Book Manger!")
        print("Select a Number to progress further")

        print("\n1- List all of the Contacts")
        print("2- Add Contacts")
        print("3- Update an existing Contact")
        print("4- Delete a Contact")
        print("5- Search a Contact")
        print("6- Quit")

        user_input = input("\nEnter choice number: ")
        # Operations
        if user_input == "1":
            list_contacts(contacts)
            input("\npress enter to continue")

        if user_input == "6":
            print("Bye!")
            break
        else:
            print("Please Select a Number from 1 to 6")

if __name__ == "__main__":
    main()