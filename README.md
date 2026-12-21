# CAMPUS INFORMATION EXPLORER

## Project Overview

Campus Information Explorer is a Python-based command-line application that retrieves user information from a public web API. It allows users to search records by name or city, display matching information, and export selected records into a JSON file.

The project demonstrates the practical application of Python libraries, virtual environments, web APIs, JSON processing, modular programming, exception handling, and automated software testing.

## Features

- Retrieves user records from a public REST API.
- Normalizes raw JSON data into a consistent structure.
- Supports case-insensitive search by name and city.
- Displays user information and matching record counts.
- Exports matching records into a JSON file.
- Provides friendly messages when no matching records are found.
- Handles API retrieval and JSON export errors.
- Includes automated unit tests using pytest.

## Technologies Used

- Python 3
- Requests
- JSON
- Pytest
- Pathlib
- PyCharm
- Git and GitHub

## API Source

JSONPlaceholder Users API:

[https://jsonplaceholder.typicode.com/users](https://jsonplaceholder.typicode.com/users)

The API provides sample user information for development and testing purposes.&#x20;

## Project Structure

| File or Directory           | Description                                           |
| --------------------------- | ----------------------------------------------------- |
| `main.py`                   | Main application and command-line interface           |
| `api_client.py`             | API retrieval and response validation                 |
| `services.py`               | Data normalization and filtering                      |
| `storage.py`                | JSON file export                                      |
| `requirements.txt`          | Project dependencies                                  |
| `tests/test_services.py`    | Automated unit tests                                  |
| `tests/fixtures/users.json` | Local JSON test data                                  |
| `output/`                   | Generated JSON output files                           |
| `evidence/`                 | Testing logs and screenshots                          |
| `README.md`                 | Project documentation                                 |
| `.gitignore`                | Excludes unnecessary local files from version control |

## Installation and Setup

1. Clone the project repository:

   `git clone https://github.com/zhh935/campus_explorer.git`

2. Open the project directory:

   `cd campus_explorer`

3. Create a virtual environment:

   `python -m venv .venv`

4. Install the required dependencies using Windows PowerShell:

   `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`

## Running the Application

Execute the following command:

`.\.venv\Scripts\python.exe main.py`

1. Enter a name to search or leave the field blank.
2. Enter a city to search or leave the field blank.
3. View the matching records and record count.
4. Enter `y` to export the matching records or `n` to decline.

Leaving both search fields blank displays all available records.

If no matching records are found, the application displays a friendly message and skips the export prompt.

## JSON Output

Exported records are saved to:

`output/matching_users.json`

Each normalized record contains the following fields:

- ID
- Name
- Email
- City
- Company

Missing city or company information is represented as `Unknown`.

## Error Handling

The application includes exception handling for API retrieval failures and JSON file-writing errors. Friendly messages are displayed to help users understand the encountered problem.

Normal API retrieval, no-match handling, successful JSON export, and simulated export failure handling were verified. API failure handling was implemented but its failure simulation remains pending.

## Automated Testing

Run the automated tests using:

`.\.venv\Scripts\python.exe -m pytest -v`

| Test Case               | Expected Result                                             | Status |
| ----------------------- | ----------------------------------------------------------- | ------ |
| Case-insensitive search | Returns the correct matching user regardless of letter case | Passed |
| No matching records     | Returns an empty list                                       | Passed |
| Missing address or city | Returns Unknown without crashing                            | Passed |

### Test Results

- Total tests: 3
- Passed: 3
- Failed: 0
- Pass rate: 100%
- Recorded execution time: 0.11 seconds

The tests use local JSON fixture data to avoid dependency on internet connectivity.

## Limitations

- Live API retrieval requires an internet connection.
- The application uses sample data from an external API.
- Searching is limited to name and city.
- The application operates through a command-line interface.
- Exporting to the same output path replaces the previous JSON file.

## Project Contributors

- Partner A: Zhastin Mae Siervo
- Partner B: Ma. Rita Santos

Individual contributions, encountered problems, solutions, and testing evidence are documented in the shared contribution log.

## AI Assistance Disclosure

AI assistance was used for clarification, debugging guidance, code suggestions, automated testing guidance, and documentation preparation.&#x20;
