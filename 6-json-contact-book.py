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

    # Handle a JSON file with white space
    except json.JSONDecodeError:
        with open(input_file, 'w', encoding="utf-8") as file:
            file.write("[]")
    
    save()
    return contact_list

# List all of the contacts
def list_contacts(contacts):
    if contacts:
        for contact in contacts:
            print(f"\nContact ID: {contact["id"]}")
            print(f"Contact Name: {contact["name"]}")
            print(f"Contact Email: {contact["email"]}")
            print(f"Tags: {", ".join(str(tag) for tag in contact["tags"])}")
    else:
        print("There Are No Contacts, Add One.")


# Add New Contact
def add_contact(contacts):
    while True:
        if contacts:
            contact_id = max(contact["id"] for contact in contacts) + 1
        else:
            contact_id = 1

        all_tags = []
        while True:
            # Name Input
            name_inp = input("Enter Contact Name: ").strip()
            if not name_inp:
                print("Please enter a valid name")
            else:
                break

        while True:
            # Email Input
            email_inp = input("Enter Contact Email: ").strip()
            if not email_inp:
                print("Please enter a valid Email")
            else:
                break

        # tags Inputs
        adding_tags = True
        while adding_tags:
            tag_input = input("Enter a tag: ").strip()
            if not tag_input:
                print("Please enter a valid tag name")
                continue

            all_tags.append(tag_input)
            while True:
                yesno = input("Do you want to add more tags? yes/no: ").strip().lower()
                if yesno in ("yes", "y"):
                    break
                if yesno in ("no", "n"):
                    adding_tags = False
                    break
                print("Please enter either yes or no")

        contacts.append({
            "id": contact_id,
            "name": name_inp,
            "email": email_inp,
            "tags": all_tags
        })
        save()
        print(f"Contact '{name_inp}' added.")

        while True:
            final_inp = input("Do you want to add more contacts? yes/no: ").strip().lower()
            if final_inp in ("yes", "y"):
                break
            if final_inp in ("no", "n"):
                return
            print("Please enter either yes or no")

def update_contact(contacts):
    if contacts:
        # Last User ID
        max_id = max(contact["id"] for contact in contacts)
        Edit = True

        while Edit:
            while True:
                user_id = input(f"Select a Contact from ID 1 to {max_id}: ")
                try: 
                    # User ID - 1 = List Index 
                    user_id = int(user_id) - 1 if int(user_id) > 0 else max_id
                    current_contact = contacts[user_id]
                    break
                except IndexError:
                    print(f"Please enter a Number from 1 to {max_id}")
                except ValueError:
                    print(f"Please enter a Number from 1 to {max_id}")
            while True:  
                # Settings 
                    print(f"\n1- Name: {current_contact['name']}")
                    print(f"2- Email: {current_contact['email']}")
                    print(f"3- Tags: {", ".join(str(tag) for tag in current_contact["tags"])}")
                    print("4- End editing\n")
                    setting_id = input("Select a number for the setting you want to change: ").strip()

                    # Name Input
                    if setting_id == "1":
                        while True:
                            name_inp = input("Enter Contact Name: ").strip()
                            if not name_inp:
                                print("Please enter a valid name")
                            else:
                                current_contact["name"] = name_inp
                                break
                    
                    # Email Input
                    elif setting_id == "2":
                        while True:
                            email_inp = input("Enter Contact Email: ").strip()
                            if not email_inp:
                                print("Please enter a valid Email")
                            else:
                                current_contact["email"] = email_inp
                                break
                    
                    # Exit and Current setting of Contact 
                    elif setting_id == "4":
                        print(f"\nCurrent Settings of contact {current_contact["name"]}")
                        print(f"Contact ID: {current_contact["id"]}")
                        print(f"Contact Email: {current_contact["email"]}")
                        print(f"Tags: {", ".join(str(tag) for tag in current_contact["tags"])}")
                        break
                    else:
                        print("Select a Number from 1 to 4")
            
            # Final Question
            while True:
                final_inp = input("\nDo you want to edit more contacts? yes/no: ").strip().lower()
                if final_inp in ("yes", "y"):
                    Edit = True
                    break
                if final_inp in ("no", "n"):
                    Edit = False
                    break
                print("Please enter either yes or no")
    else:
        print("There are no contacts to Modify. Add one.")
        input("\npress enter to continue")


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
        
        elif user_input == "2":
            add_contact(contacts)
        
        elif user_input == "3":
            update_contact(contacts)

        elif user_input == "6":
            print("Bye!")
            break
        else:
            print("Please Select a Number from 1 to 6")

if __name__ == "__main__":
    main()