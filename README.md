# IS 3020 Final Project

## Student and Project Information

- Student name: Kishan Patel
- GitHub username: Kishan711
- Project title: Sales Prospect Tracker
- Application purpose: A command line Python application for managing sales prospects

## How to Run the Application
Requirements
- Python 3.x
- PyCharm Community Edition or Professional
- All project files downloaded from the GitHub repository

Steps
- Open the project in PyCharm.
- Make sure the data folder and prospects.csv file are included in the project.
- Open main.py.
- Run main.py.
- The main menu will appear in the console.
- Select menu options by entering the corresponding number.

## Major Features

- Add a new sales prospect.
- View all saved prospects.
- Search for prospects by company name or contact name.
- Update an existing prospect.
- Delete a prospect.
- View overdue, due today, and upcoming follow-ups.
- Automatically save all prospect information to a CSV file.
- Load saved prospect information each time the application starts.
- Validate phone numbers, email addresses, and follow-up dates before saving records.

## Python Concepts Used

- Variables store user input and menu selections.
- Functions organize the application into smaller reusable tasks.
- Lists store all prospect records while the program is running.
- Dictionaries represent each individual prospect.
- Conditional statements control menu choices, validation, and follow-up status.
- Loops keep the application running until the user exits and process multiple prospect records.
- File handling loads and saves data using a CSV file.
- Exception handling (try/except) prevents the program from crashing when files are missing or invalid input is entered.
## Data Files

prospects.csv

This file stores all prospect records.

Each row represents one prospect.

Fields include:

- Company Name
- Contact Name
- Phone Number
- Email Address
- Follow-Up Date
- Status
- Notes

The file is loaded when the application starts and updated whenever records are added, edited, or deleted.
## Testing Summary
The application was tested using several scenarios, including:

- Adding multiple prospect records.
- Searching using full company names.
- Searching using partial company names.
- Searching without matching records.
- Updating existing prospects.
- Deleting prospect records.
- Viewing overdue and upcoming follow-ups.
- Entering invalid phone numbers.
- Entering invalid email addresses.
- Entering invalid follow-up dates.
- Running the application when the CSV file was empty.
- Running the application when the CSV file did not exist to verify file exception handling.
- Saving records and confirming they loaded correctly after restarting the application.

## AI Use

ChatGPT was used during the improvement stage of the project after the original working version was completed.

AI assistance was used to:

- Improve code organization.
- Add clearer function comments and documentation.
- Improve input validation.
- Improve formatting of displayed records.
- Improve error messages.
- Suggest additional testing scenarios.
- Improve the README documentation.

The application logic, testing, and final implementation were reviewed and verified before submission.