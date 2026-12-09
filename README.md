# Monthly Budget Tracker
### Team: Earl, Gurraj, Isaac - COMP 1110, Fall 2026
#### Repository: https://github.com/earlakene2007/Comp-1110-group-project.git
#### Interactive app: https://ai.studio/apps/7dfe4055-02e9-43f1-9069-e12b0938ee1a
## Description:
This project is a monthly budget tracker that tracks, organizes, analyzes, and reports on a user's expenses, spending limit, and income. Users can enter monthly incomes, set a monthly spending limit, and record expenses by category. The program will calculate total monthly income, total expenses, and the remaining balance. It will also show spending by category and tell users whether they have exceeded their spending limit.
## Functions:

# Gurraj's Functions:
- validate_amount(): Makes sure the amount input is positive or none if invalid.
- add_income(): adds income to the monthly budget, ie what the program will compare the total monthly expenses to.
- calculate_total_income(): calculates the sum of the recorded income.
# Isaac's Functions:
- add_expense(): adds the expense with its category.
- calculate_total_expense(): calculates the sum of all the monthly expenses.
- calculate_category_total(): Returns the amount in each category.
# Earl's Functions:
- get_spending_limit(): Asks the user for a spending limit.
- calculate_balance(): calculates the total income minus the total expenses.
- check_budget(): compares the final balance against the monthly budget.
- get_expenses_by_category(): Organizes the user's expenses into categories.
- generate_summary(): Generates a readable summary of income, spending limit, expenses, and expenses broken down by category.
# Group Effort:
- def main(): Main function that inputs the values for the other functions.
## Known limitations
The program is picky when inputting months. It will not allow misspelled or abbreviated months (ex., "Dec" or "Deccember") and will ask for a valid month.
The program does not allow users to subtract any inputs and will not allow numerical inputs with commas. Ex. 1,200 or 24,500.
## Sources:
Earl's:
- Tutorial for GitHub: https://www.youtube.com/watch?v=a9u2yZvsqHA
- Tutorial for Python dictionaries: https://www.youtube.com/watch?v=4t10v2QmTHU&list=PL8HmoRTjTSlEgS2GsFaDr9zDLC1xD9FZf&index=20
- Tutorial for while loops: https://www.youtube.com/watch?v=x6L-QdezfaY&t=1s
- Tutorial for lists: https://www.youtube.com/watch?v=DUnY6l482Lk&t=8s
- Google Copilot and ChatGPT for indentation, formatting and general unseen errors and inquiries.

Gurraj's:
- Quan Nguyen, COMP 1110 Group Final Project instructions, Thompson Rivers University — Used to guide the project structure, testing requirements, documentation, and teamwork.
  - Python documentation — Python syntax, functions, classes, and data structures.
  - How to use GitHub: https://www.youtube.com/watch?v=0IkPdwGrpCc
  - pytest documentation — Writing and running automated tests.
  - ChatGPT and Google Copilot for formatting, website, and general information.

Isaac's:
- Python documentation on lists and dictionaries — Helped me understand how `budget.expenses` stores each expense as a record with an amount and a category. https://docs.python.org/3/tutorial/datastructures.html
- Python documentation on `for` loops — Helped me understand how my functions go through expense records one at a time to calculate totals. https://docs.python.org/3/tutorial/controlflow.html#for-statements
- Python documentation on string methods — Helped me understand how `.strip()` removes spaces from the ends of category names and `.lower()` converts them to lowercase. https://docs.python.org/3/library/stdtypes.html#string-methods
- pytest documentation — Used as a reference for testing expense recording, total expenses, and spending by category. https://docs.pytest.org/
- OpenAI ChatGPT — Provided draft code and pytest examples for `add_expense()`, `calculate_total_expenses()`, and `calculate_category_total()`. It also helped me troubleshoot my test setup. https://chatgpt.com/
