import json
from pathlib import Path

# read the json file
input_dir = Path("data")
input_file = input_dir / "contacts.json"

try:
    with open (input_file, 'r') as file:
         # Load the JSON File as a dict
        file_data = json.load(file)
        print(file_data)

except FileNotFoundError:
    with open(input_file, 'w') as file:
        print(f"Created default settings in {input_file}")