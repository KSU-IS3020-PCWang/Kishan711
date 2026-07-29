# AI Improvement Record

## Original Development

The original version of the Sales Prospect Tracker was developed using the Python concepts learned throughout IS 3020, including functions, loops, lists, dictionaries, CSV file handling, and exception handling. I first created a working version of the application that allowed users to add, view, search, delete, load, and save prospect records. The original working version was committed before any AI-assisted improvements were made.
## AI Tools Used

ChatGPT
## Improvements Requested

After completing the original working version, I used ChatGPT to help improve the quality of the application. The main requests included:

- Improving input validation for phone numbers, email addresses, and dates.
- Improving the organization of functions.
- Making the menu and program output easier to read.
- Adding function docstrings and comments.
- Suggesting better error handling with try/except.
- Reviewing the README documentation.
- Suggesting additional testing scenarios.
## Changes Accepted

I accepted several AI assisted improvements after reviewing how each change worked. Input validation was added for phone numbers, email addresses, and follow up dates so invalid information would not be saved. A fixed list of prospect statuses was added to keep records consistent. The application was also improved by adding an update feature, duplicate prospect checking, follow up reporting, clearer output, and additional file error handling.

I accepted these changes because they made the application more reliable and easier to use. I tested each feature by entering valid and invalid information, updating records, searching for partial names, restarting the application, and confirming that the CSV file saved and loaded correctly. I also reviewed the code so I could explain the purpose of each function and condition.## What I Learned

Using AI showed me how to improve an existing Python program instead of simply generating code. I learned better ways to organize functions, validate user input, improve documentation, and handle errors while keeping the application easy to understand. Reviewing each suggested improvement helped me better understand why the changes were useful and how they made the application more reliable.

## Changes Rejected or Revised
Some AI suggestions were rejected or simplified because they used techniques beyond the scope of IS 3020 or made the program unnecessarily complicated. I did not use advanced object oriented programming, a database, a graphical interface, or external libraries. I kept the application based on functions, lists, dictionaries, conditionals, loops, CSV files, and try/except.

I also revised some suggested validation and formatting so the code remained beginner friendly and consistent with the style used in class. These changes allowed me to improve the application without making it difficult to understand or explain.