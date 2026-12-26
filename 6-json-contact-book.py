import json
from pathlib import Path
from os import mkdir

# read the json file
input_dir = Path("data")
input_file = input_dir / "contacts.json"

# Creates the dir and file if the file/folder doesn't exist
if Path.is_file(input_file) is False:
    mkdir(input_dir)
    with open(input_file, 'w', encoding="utf-8")  as file:
        file.write("{}")

# Load all Contacts
def load_contacts():
    # If the JSON File is empty
    try:
        with open (input_file, 'r', encoding="utf-8")  as file:
         # Load the JSON File as a dict
            contacts = json.load(file)
            # If there are no contacts
            if not contacts:
                contacts = "There Are No Contacts, Add One."
    # Handle a JSON file with white space
    except json.JSONDecodeError:
        with open(input_file, 'w', encoding="utf-8")  as file:
            file.write("{}")
        contacts = "There Are No Contacts, Add One."
    
    return contacts

# Main program
def main():
    contacts = load_contacts()
    print(contacts)


if __name__ == "__main__":
    main()