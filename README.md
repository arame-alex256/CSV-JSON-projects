# CSV-JSON-Projects

A collection of Python projects focused on learning CSV and JSON processing, handling structured data, and building simple automation tools.

These projects cover the basics of working with CSV files, starting with simple data structures and progressing toward file reading and data analysis.

## Starter Python Project

### Project 0: Sales List

Uses a list of dictionaries to store and display product information.

- Displays product names and prices.
- Formats floating-point prices to two decimal places while keeping integer prices unchanged.
- Calculates the total price of all products.

## CSV Projects

### Project 1: CSV Reader

Reads product information from a CSV file in the `data/` directory using Python's built-in `csv.DictReader`.

- Reads product names, prices, and quantities.
- Handles missing column values by displaying `"N/A"`.
- Converts prices from strings to floating-point numbers.
- Uses `0` as a fallback when a price cannot be converted.
- Handles missing files with basic exception handling.
- Formats prices to two decimal places.

### Project 2: CSV Analyzer

Organizes the data from the CSV file using different Python's built-in functions and gives a structured output.

- Filter the products, and skip products with issues such as missing a name value, negative or non-number value.
- Stores the products into a list where name is a `str`, price is a `float` and quantity is an `int`.
- Calculates the total number of products after the filter.
- Calculates the total inventory value using price x quantity.
- Calculates the highest price with `max()` function and match it with the products with the same price if there are products.
- Calculates the average price of the all products if there are products.
- Finds products that have lower quantities than a chosen threshold value and returns a message if there was no such product.
- Prevents from running the other functions in case of any error.

### Project 3: CSV Cleaner

A Python script that cleans and validates messy CSV product data, separating valid products from rows that contain errors.

- Reads product data from a CSV file using `csv.DictReader`.
- Removes unnecessary white space from product names, prices, and quantities.
- Detects rows containing more than the expected number of values.
- Identifies products with missing or empty names.
- Validates prices and quantities by converting them to numeric types.
- Rejects rows with non-numeric or invalid price and quantity values.
- Rejects products with negative prices or quantities while allowing zero values.
- Detects duplicate product names and keeps the first valid occurrence.
- Separates valid products from rejected rows with explanations for each error.
- Saves cleaned product data to `produced_files/clean_products.csv` using `csv.DictWriter`.
- Saves rejected rows and their error messages to `produced_files/rejected_rows.csv`using `csv.DictWriter`.
- Creates the output directory automatically with `path` and reports the number of accepted and rejected products.

### Project 4: CSV Sales Report

A full Python workflow that get the information from a CSV file, gives a complete report with rejected rows.

- Reads daily product report from a CSV file using `csv.DictReader`. 
- Gives Errors if there is no or an empty CSV file
- Removes unnecessary white space from product names, prices, and quantities.
- Identifies products with missing or empty names.
- Identifies products with missing, empty, or invalid format dates.
- Identifies products with missing, empty, negative, non-numeric or other invalid formats prices.
- Identifies products with missing, empty, negative, non-numeric or other invalid quantities.
- Saves rejected rows and correct products into a list
- Creates a `.csv` file to store rejected products with their error
- Creates a `.txt` file to store correct product's reported data
- Callculates the **total number of records**, **quantities sold** and the **total revenue**
- Groups individual products by their **total quantities sold** and the **total revenue** for each
- Finds the top performed products which had the **highest quantities sold** and the **highest revenue produced**
- Gives a daily report of revenue produced
- Saves all of the Report in a `.txt` file

## JSON Projects

### Project 5: JSON Settings Manager

A user terminal project, allows user to open a JSON file and change its settings.

- Uses default value if a value is missing or the file is empty
- Turn the app name into string if it's other value in JSON file
- Turn the currency into string if it's other value in JSON file
- Use default value if app name is empty
- Use default value if currency is empty
- Use default value if low stuck threshold is float, negative, invalid format or empty
- Use default value if show summary is not a boolean
- Save the input data into a dictionary
- Print the values and get the user's input
- Exits only if the user enter 5 as an input
- Does not allow space as a valid input for app name
- Does not allow space as a valid input for currency
- Does not allow negative value as a valid input for low stuck threshold
- Only allows yes or no as a valid input for show summary setting
- If the user's input is invalid, runs untill it gets a valid input

### Project 6: JSON Contact Manager

A CRUD Application that uses JSON to create new contacts, list existing contacts, update and delete contacts.

- Uses JSON File to store Contacts Data
- Generates Uniqe ID for each Contact
- Creates the JSON File if it doesn't exist
- Validate the JSON Data and save them into an existing List
- Save the final corrected data back to the JSON File
- Save `[]` if the File is empty or corrupt
- List contacts with their settings (ID, Name, Email and all of the Tags)
- Add new Contacts to JSON File
- Can add multiple contacts in one setting
- Update an existing contacts value
- Includes a section for updating contac's tags 
- including adding new tags, deleting tags, and clearing all of the tags and replacing them
- Can edit multiple contacts in one setting
- Can Delete an existing contact by ID, and asks for permission
- Can search for Contacts by their name in JSON File
- A Terminal Based Program

## Technologies

- Python 3
- Built-in `csv` module
- Built-in `json` module

- Built-in `path` module
- Built-in `math` module
- Built-in `date` and `datetime` modules
- Built-in `defaultdict` module
- Built-in `os` module

## Project Status

This repository is a work in progress. More CSV and JSON projects will be added as I continue learning Python and developing practical automation skills.
