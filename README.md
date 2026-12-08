# Monthly Budget Tracker
#### Repository: https://github.com/earlakene2007/Comp-1110-group-project.git
#### Interactive app: https://ai.studio/apps/7dfe4055-02e9-43f1-9069-e12b0938ee1a
## Description:
Users will enter their income, set a monthly limit, and record expenses under different categories. The program will calculate total monthly income, total expenses, and the remaining balance. It will also show spending by category and tell users whether they have exceeded their spending limit.
## Functions:
- validate_amount(): Makes sure the amount input is positive or none if invalid.
- add_income(): adds income to the monthly budget, ie what the program will compare the total monthly expenses to.
- calculate_total_income(): calculates the sum of the recorded income.
- add_expense(): adds the expense with its category.
- calculate_total_expense(): calculates the sum of all the monthly expenses.
- calculate_category_total(): Returns the amount in each category.
- get_spending_limit(): Asks the user for a spending limit.
- calculate_balance(): calculates the total income minus the total expenses.
- check_budget(): compares the final balance against the monthly budget.
- get_expenses_by_category(): Organizes the user's expenses into categories.
- generate_summary(): Generates a readable summary of income, spending limit, expenses, and expenses broken down by category.
- def main(): Main function that inputs the values for the other functions.
