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

# Update contacts
def update(contacts):
    contact_counter = 1
    # Loop through Contacts
    for contact in contacts:
        # Define Unique ID
        contact["id"] = contact_counter
        contact_counter += 1
    save()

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
        input("\npress enter to continue")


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
                user_id = input(f"Select a Contact from ID 1 to {max_id}: ").strip()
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
                    
                    # Tags Setting
                    elif setting_id == "3":
                        while True:
                            print(f"\nCurrent Tags: {current_contact['tags']}")
                            print("\n1. Add a tag")
                            print("2. Remove a tag")
                            print("3. Replace all tags")
                            print("4. Back")

                            choice = input("\nEnter your choice: ").strip()

                            # Add tags
                            if choice == "1":
                                while True:
                                    new_tag = input("Enter a new tag: ").strip()

                                    if not new_tag:
                                        print("Tag cannot be empty. Try again.")
                                        continue

                                    if any(tag.lower() == new_tag.lower() for tag in current_contact["tags"]):
                                        print("This tag already exists. Enter a new one.")
                                        continue

                                    current_contact["tags"].append(new_tag)

                                    while True:
                                        answer = input("Do you want to add another tag? (y/n): ").strip().lower()

                                        if answer in ("yes", "y"):
                                            break
                                        elif answer in ("no", "n"):
                                            break
                                        else:
                                            print("Please enter yes/y or no/n.")

                                    if answer in ("no", "n"):
                                        break

                            # Delete Tags
                            elif choice == "2":
                                while True:
                                    tag_to_delete = input("Enter the tag you want to delete: ").strip()

                                    if tag_to_delete not in current_contact["tags"]:
                                        print("Tag not found. Try again.")
                                        continue

                                    while True:
                                        answer = input(f"Are you sure you want to delete '{tag_to_delete}'? (y/n): ").strip().lower()

                                        if answer in ("yes", "y"):
                                            current_contact["tags"].remove(tag_to_delete)
                                            print("Tag deleted successfully.")
                                            break

                                        elif answer in ("no", "n"):
                                            break

                                        else:
                                            print("Please enter yes/y or no/n.")

                                    break

                           # Replace all tags (delete and add)
                            elif choice == "3":
                                while True:
                                    answer = input("Do you want to delete all of the tags? (y/n): ").strip().lower()

                                    if answer in ("yes", "y"):
                                        current_contact["tags"].clear()
                                        break

                                    elif answer in ("no", "n"):
                                        break

                                    else:
                                        print("Please enter yes/y or no/n.")

                                if answer == "no" or answer == "n":
                                    continue

                                while True:
                                    new_tag = input("Enter a new tag: ").strip()

                                    if not new_tag:
                                        print("Tag cannot be empty. Try again.")
                                        continue

                                    if any(tag.lower() == new_tag.lower() for tag in current_contact["tags"]):
                                        print("This tag already exists. Enter a new one.")
                                        continue

                                    current_contact["tags"].append(new_tag)

                                    while True:
                                        answer = input("Do you want to add another tag? (y/n): ").strip().lower()

                                        if answer in ("yes", "y"):
                                            break
                                        elif answer in ("no", "n"):
                                            break
                                        else:
                                            print("Please enter yes/y or no/n.")

                                    if answer in ("no", "n"):
                                        break

                            # Exit tags setting
                            elif choice == "4":
                                break

                            else:
                                print("Please enter a number between 1 and 4.")
                    
                    # Exit and Save Current setting of Contact 
                    elif setting_id == "4":
                        print(f"\nCurrent Settings of contact {current_contact["name"]}")
                        print(f"Contact ID: {current_contact["id"]}")
                        print(f"Contact Email: {current_contact["email"]}")
                        print(f"Tags: {", ".join(str(tag) for tag in current_contact["tags"])}")
                        save()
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

def delete_contact():
    if contact_list:
        # Last User ID
        while True:
            try:
                max_id = max(contact["id"] for contact in contact_list)
            except ValueError:
                print("There are no contacts to Delete. Add one.")
                input("\npress enter to continue")
                break
            while True:
                user_id = input(f"Select a Contact from ID 1 to {max_id}: ").strip()
                try: 
                    # User ID - 1 = List Index 
                    user_id = int(user_id) - 1 if int(user_id) > 0 else max_id
                    current_contact = contact_list[user_id]
                    break
                except IndexError:
                    print(f"Please enter a Number from 1 to {max_id}")
                except ValueError:
                    print(f"Please enter a Number from 1 to {max_id}")
            
            # Check if it want to Delete or Not
            while True: 
                final_inp = input(f"\nDo you want to delete {current_contact["name"]}? yes/no: ").strip().lower()
                if final_inp in ("yes", "y"):
                    contact_list.remove(current_contact)
                    update(contact_list)
                    print("Contact deleted successfully.") 
                    break
                if final_inp in ("no", "n"):
                    break
                print("Please enter either yes or no")
            
            # Check if it wants to delete more users
            while True: 
                final_inp = input(f"\nDo you want to delete more contacts? yes/no: ").strip().lower()
                if final_inp in ("yes", "y"):
                    break
                if final_inp in ("no", "n"):
                    return
                print("Please enter either yes or no")
            
    else:
        print("There are no contacts to Delete. Add one.")
        input("\npress enter to continue")

def search_contact(contacts):
    if contacts:
        while True:
            search = input("Enter a Contact name to search: ").strip().lower()
            if not search:
                print("Search Something.")
                continue
            
            # Save all of the Contacts on this list
            Result = []
            for contact in contacts:
                if search in contact["name"].strip().lower():
                    Result.append(contact)
                    continue
            try:
                length_result = len(Result)
            except ValueError:
                length_result = 0

            # More than one contact
            if length_result > 1:
                print(f"\n{length_result} Contacts were found with this name")
                for contact in Result:
                    print(f"\nContact ID: {contact["id"]}")
                    print(f"Contact Name: {contact["name"]}")
                    print(f"Contact Email: {contact["email"]}")
                    print(f"Tags: {", ".join(str(tag) for tag in contact["tags"])}")

            # One Contact
            elif length_result == 1:
                print("\n1 Contact was found with this name")
                print(f"\nContact ID: {Result[0]["id"]}")
                print(f"Contact Name: {Result[0]["name"]}")
                print(f"Contact Email: {Result[0]["email"]}")
                print(f"Tags: {", ".join(str(tag) for tag in Result[0]["tags"])}")
            
            # No contact
            else:
                print("No contact was found with this name")
            
            # Check if it wants to search more users
            while True: 
                final_inp = input(f"\nDo you want to search more contacts? yes/no: ").strip().lower()
                if final_inp in ("yes", "y"):
                    break
                if final_inp in ("no", "n"):
                    return
                print("Please enter either yes or no")
            
    else:
        print("There are no contacts to Search. Add one.")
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

        user_input = input("\nEnter choice number: ").strip()
        # Operations
        if user_input == "1":
            list_contacts(contacts)
            input("\npress enter to continue")
        
        elif user_input == "2":
            add_contact(contacts)
        
        elif user_input == "3":
            update_contact(contacts)
        
        elif user_input == "4":
            delete_contact()
        
        elif user_input == "5":
            search_contact(contacts)

        elif user_input == "6":
            print("Bye!")
            break
        else:
            print("Please Select a Number from 1 to 6")

if __name__ == "__main__":
    main()